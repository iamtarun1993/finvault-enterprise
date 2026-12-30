from fastapi import APIRouter

from app.schemas.org import NewOrg
from app.db.session import SessionDep
from app.services.org_service import create_org

orgRouter = APIRouter(
    prefix="/orgs"
)

@orgRouter.post("/add")
def add_role(new_org: NewOrg, session: SessionDep):
    res = create_org(new_org.name, session)
    return {"response": res}
