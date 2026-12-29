from fastapi import APIRouter

from app.services.user_service import create_user
from app.schemas.user import NewUser
from app.db.session import SessionDep


router = APIRouter(
    prefix="/auth"
)

@router.post("/register")
def register_user(new_user: NewUser, session: SessionDep):
    user = create_user(new_user=new_user, session=session)

    return {"response": user}