from fastapi import APIRouter

from app.services.user_service import create_user, login_user
from app.schemas.user import NewUser, UserLogin
from app.db.session import SessionDep


authRouter = APIRouter(
    prefix="/auth"
)

@authRouter.post("/register")
def register_user(new_user: NewUser, session: SessionDep):
    user = create_user(
        new_user = new_user, 
        session = session
    )

    return {"response": user}

@authRouter.post("/login")
def login(user_login: UserLogin, session: SessionDep):
    res = login_user(user_login, session)
    return res
    