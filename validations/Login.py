from pydantic import BaseModel, EmailStr

class LoginSchemma(BaseModel):
    email: EmailStr
    password: str
