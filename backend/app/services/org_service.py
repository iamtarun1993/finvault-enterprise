from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.org import Org
from fastapi import HTTPException



def get_org_by_name(name: str, session: Session) -> Org:
    stmt = select(Org).where(Org.name == name)
    org = session.scalar(stmt)
    return org

def create_org(org_name: str, session: Session) -> Org:
    existing_org = get_org_by_name(org_name, session)
    if existing_org:
        raise HTTPException(status_code=400, detail="Organization already created")
    
    db_org = _create_org_record(org_name, session)

    return db_org

def _create_org_record(org_name: str, session: Session):
    db_org = Org(name=org_name)

    session.add(db_org)
    session.commit()
    session.refresh(db_org)

    return db_org

def get_or_create_org(org_name: str, session: Session):
    org = get_org_by_name(org_name, session)
    if org:
        return org
    else:
        new_org = _create_org_record(org_name, session)
        return new_org

