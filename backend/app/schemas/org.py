from pydantic import BaseModel


class NewOrg(BaseModel):
    name: str