from fastapi import APIRouter

from app.db.session import SessionDep
from app.services.role_service import create_role
from app.schemas.role import NewRole

roleRouter = APIRouter(
    prefix="/roles"
)

@roleRouter.post("/add")
def add_role(new_role: NewRole, session: SessionDep):
    res = create_role(name=new_role.name, session=session)
    return {"response": res}
