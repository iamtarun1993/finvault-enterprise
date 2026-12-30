from pydantic import BaseModel


class NewOrganization(BaseModel):
    name: str