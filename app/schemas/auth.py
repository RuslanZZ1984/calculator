from pydantic import BaseModel, EmailStr


class SignUpRequest(BaseModel):
    email: EmailStr
    username: str
    password: str


class SignInRequest(BaseModel):
    email: EmailStr
    password: str