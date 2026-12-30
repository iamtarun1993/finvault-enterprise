from pydantic import BaseModel
from typing import Optional

class NewOrgUser(BaseModel):
    org_id: Optional[str] = None
    org_name: Optional[str] = None

    role_id: Optional[str] = None
    role_name: Optional[str]= None

    user_id: str