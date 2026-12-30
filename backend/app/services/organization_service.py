from sqlalchemy.orm import Session
from sqlalchemy import Select
from app.models.organization import Organization
from fastapi import HTTPException


def get_org_by_name(name: str, session: Session):
    stmt = Select(Organization).where(Organization.name == name)
    org = session.scalar(stmt)
    return org


def create_organization(org_name: str, session: Session):
    existing_org = get_org_by_name(org_name, session)
    if existing_org:
        raise HTTPException(status_code=400, detail="Organization already created")
    

    db_org = Organization(
        name=org_name
    )

    session.add(db_org)
    session.commit()
    session.refresh(db_org)

    return True