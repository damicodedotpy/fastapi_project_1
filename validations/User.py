from pydantic import BaseModel, Field, EmailStr, field_validator

class UserSchema(BaseModel):
    name: str=Field(max_length=20)
    last_name: str=Field(max_length=20)
    email: EmailStr
    phone_number: str=Field(max_length=10)
    role: str=Field(max_length=15)
    password: str=Field(min_length=8)
    
    # @field_validator('password')
    # @classmethod
    # def validate_password(cls, password_value):
    #     if len(password_value) < 8:
    #         raise ValueError('El password debe tener al menos 8 caracteres.')
    #     return password_value
        