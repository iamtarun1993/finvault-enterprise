
from fastapi import HTTPException

from app.schemas.user import NewUser
from app.models.user import User
from sqlalchemy import select
from sqlalchemy.orm import Session
from pwdlib import PasswordHash


password_hash = PasswordHash.recommended()


def get_hashed_password(password: str) -> str:
    return password_hash.hash(password)


def get_user_by_email(email_id: str, session: Session) -> User | None:
    stmt = select(User).where(User.email == email_id)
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


