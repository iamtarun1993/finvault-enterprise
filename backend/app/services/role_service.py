from sqlalchemy.orm import Session
from app.models.role import Role
from sqlalchemy import Select
from fastapi import HTTPException

def get_role_by_name(name: str, session: Session):
    stmt = Select(Role).where(Role.name == name)
    role = session.scalar(stmt)
    return role

def create_role(name: str, session: Session):
    name = name.upper()

    existing_role = get_role_by_name(name, session)
    if existing_role:
        raise HTTPException(status_code=400, detail="Role already created")

    db_role = Role(
        name=name
    )

    session.add(db_role)
    session.commit()
    session.refresh(db_role)
    return True