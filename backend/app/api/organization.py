from fastapi import APIRouter

from app.schemas.organization import NewOrganization
from app.db.session import SessionDep
from app.services.organization_service import create_organization

orgRouter = APIRouter(
    prefix="/organizations"
)

@orgRouter.post("/add")
def add_role(new_org: NewOrganization, session: SessionDep):
    res = create_organization(new_org.name, session)
    return {"response": res}
