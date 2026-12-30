from fastapi import APIRouter

from app.schemas.org_users import NewOrgUser
from app.db.session import SessionDep
from app.services.org_users_service import map_org_users_role


orgUsersRouter = APIRouter(
    prefix="/org-users"
)

@orgUsersRouter.post("/add")
def map_org_users(new_org_user: NewOrgUser, session: SessionDep):
    res = map_org_users_role(new_org_user, session)

    return { "response": res}
