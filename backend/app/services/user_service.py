
from fastapi import HTTPException
from datetime import datetime, timedelta, timezone
from app.schemas.user import NewUser, UserLogin
from app.models.user import User
from sqlalchemy import select
from sqlalchemy.orm import Session
from pwdlib import PasswordHash
import os
import jwt

password_hash = PasswordHash.recommended()
JWT_ALGORITHM = "HS256"
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

def generate_access_token(user: User):
    payload =  {
        "user_id" : str(user.id),
        "iat": datetime.now(timezone.utc),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
    }

    token = jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
    return token

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def get_hashed_password(password: str) -> str:
    return password_hash.hash(password)

def get_user_by_email(email: str, session: Session) -> User | None:
    stmt = select(User).where(User.email == email)
    user = session.scalar(stmt)
    return user

def create_user(new_user: NewUser, session: Session):
    existing_user = get_user_by_email(new_user.email, session=session)
    if existing_user:
        raise HTTPException(status_code=400, detail="User already registered")

    db_user = User(
        email = new_user.email,
        full_name = new_user.full_name,
        hashed_password = get_hashed_password(new_user.password)
    )

    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user.view_user()

def login_user(user_login: UserLogin, session: Session):
    existing_user = get_user_by_email(email=user_login.email, session=session)
    if not existing_user:
        raise HTTPException(status_code=401, detail="User not found")

    is_password_matched = verify_password(user_login.password, existing_user.hashed_password)

    if is_password_matched == False:
        raise HTTPException(status_code=401, detail="Email and password mismatch")

    access_token = generate_access_token(existing_user)

    return {
        "access_token": access_token
    }