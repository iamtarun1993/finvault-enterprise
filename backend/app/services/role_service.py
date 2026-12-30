from sqlalchemy.orm import Session
from app.models.role import Role
from sqlalchemy import Select
from fastapi import HTTPException

def get_role_by_name(name: str, session: Session):
    name = name.upper()
    stmt = Select(Role).where(Role.name == name)
    role = session.scalar(stmt)
    return role

def create_role(name: str, session: Session):
    existing_role = get_role_by_name(name, session)
    if existing_role:
        raise HTTPException(status_code=400, detail="Role already created")

    db_role = add_role(name, session)
    return db_role

def add_role(name: str, session: Session):
    name = name.upper()
    db_role = Role(
        name=name
    )

    session.add(db_role)
    session.commit()
    session.refresh(db_role)
    return db_role

def get_or_create_role(role_name: str, session: Session):
    role = get_role_by_name(role_name, session)
    if role:
        return role
    else:
        new_role = add_role(role_name, session)
        return new_role