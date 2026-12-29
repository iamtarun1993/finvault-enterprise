import os
from urllib.parse import quote_plus

class DatabaseSettings():
    def __init__(self):
        self.POSTGRES_USER: str = os.getenv("POSTGRES_USER")
        self.POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD")
        self.POSTGRES_PORT: int = int(os.getenv("POSTGRES_PORT", 5432))
        self.POSTGRES_HOST: str = "localhost"
        self.POSTGRES_DB = os.getenv("POSTGRES_DB")

    @property
    def DATABASE_URL(self)-> str:
        password = quote_plus(self.POSTGRES_PASSWORD)

        return (
            f"postgresql+psycopg://{self.POSTGRES_USER}:{password}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

databaseSettings = DatabaseSettings()