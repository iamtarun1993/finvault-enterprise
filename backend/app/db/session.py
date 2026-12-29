from typing import Annotated
from sqlalchemy_utils import database_exists, create_database
from sqlalchemy import create_engine
from app.core.config import databaseSettings
from sqlalchemy.orm import Session
from fastapi import Depends

engine = create_engine(databaseSettings.DATABASE_URL)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

def ensure_database_exits():
    if not database_exists(engine.url):
        create_database(engine.url)
        print("Database created.")
    else:
        print("Database already exists.")


        
