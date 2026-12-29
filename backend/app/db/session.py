from sqlalchemy_utils import database_exists, create_database
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import databaseSettings

engine = create_engine(databaseSettings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def ensure_database_exits():
    if not database_exists(engine.url):
        create_database(engine.url)
        print("Database created.")
    else:
        print("Database already exists.")
