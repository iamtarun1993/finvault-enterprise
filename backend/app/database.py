import os
from sqlalchemy import create_engine
from sqlalchemy_utils import database_exists, create_database
from urllib.parse import quote_plus

class Settings():
    def __init__(self):
        self.POSTGRES_USER: str = os.getenv("POSTGRES_USER")
        self.POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD")
        self.POSTGRES_PORT: int = int(os.getenv("POSTGRES_PORT", 5432))
        self.POSTGRES_HOST: str = "localhost"
        self.POSTGRES_DB = os.getenv("POSTGRES_DB")

settings = Settings()

def build_url()-> str:
    password = quote_plus(settings.POSTGRES_PASSWORD)

    return (
        f"postgresql+psycopg://{settings.POSTGRES_USER}:{password}"
        f"@{settings.POSTGRES_HOST}:{settings.POSTGRES_PORT}/{settings.POSTGRES_DB}"
    )


def ensure_database_exits():
    DB_URL = build_url()

    print("db url----------------", DB_URL)
    engine = create_engine(DB_URL)

    if not database_exists(engine.url):
        create_database(engine.url)
        print("Database created.")
    else:
        print("Database already exists.")
