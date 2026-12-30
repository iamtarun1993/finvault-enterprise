from pydantic import BaseModel

class NewRole(BaseModel):
    name: str