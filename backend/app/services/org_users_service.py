

from app.schemas.org_users import NewOrgUser
from sqlalchemy.orm import Session
from app.models.org_user import OrgUser
from app.services.role_service import get_or_create_role
from .org_service import get_or_create_org
from fastapi import HTTPException
from sqlalchemy import select

def get_org_user(org_id: str, user_id: str, session: Session):
    stmt = select(OrgUser).where(
        OrgUser.org_id == org_id,
        OrgUser.user_id == user_id
    )
    org_user = session.scalar(stmt)
    return org_user

def map_org_users_role(new_org_user: NewOrgUser, session: Session):
    org_id = None
    role_id = None
    user_id = new_org_user.user_id

    if new_org_user.org_name and new_org_user.org_id:
        raise HTTPException(status_code=400, detail="Please provide any one of (org_name or org_id)")
    elif new_org_user.org_name:
        new_or_old_org = get_or_create_org(new_org_user.org_name, session)
        org_id = new_or_old_org.id
    elif new_org_user.org_id:
        org_id = new_org_user.org_id
    else:
        raise HTTPException(status_code=400, detail="Please provide org_name or org_id")


    if new_org_user.role_name and new_org_user.role_id:
        raise HTTPException(status_code=400, detail="Please provide any of (role_id or role_name)")
    elif new_org_user.role_name:
        new_or_old_role = get_or_create_role(new_org_user.role_name, session)
        role_id = new_or_old_role.id
    elif new_org_user.role_id:
        role_id = new_org_user.role_id
    else:
        raise HTTPException(status_code=400, detail="Please provide role_name or role_id")

    existing_org_user = get_org_user(
        org_id=org_id,
        user_id=user_id,
        session=session
    )

    if existing_org_user:
        raise HTTPException(status_code=400, detail="This user already mapped with this company")

    org_users_db = OrgUser(
        org_id = org_id,
        user_id = user_id,
        role_id = role_id
    )

    session.add(org_users_db)
    session.commit()
    session.refresh(org_users_db)

    return org_users_db
