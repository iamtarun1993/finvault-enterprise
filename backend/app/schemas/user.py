from pydantic import BaseModel, EmailStr


class NewUser(BaseModel):
    email: EmailStr
    password: str
    full_name: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str