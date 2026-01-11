from pydantic import BaseModel, EmailStr, Field, validator
from uuid import UUID
from typing import Optional
import re


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RegisterRequest(BaseModel):
    user_name: str
    email: EmailStr = Field(..., description="Emai Required")
    password: str = Field(..., min_length=6, example="StrongPass1!")
    is_active: Optional[bool] = True

    @validator("password")
    def password_validator(cls, value: str) -> str:
        errors = []
        if not re.search(r"[A-Z]", value):
            errors.append("Password must contain at least one uppercase letter")
        if not re.search(r"[a-z]", value):
            errors.append("Password must contain at least one lowercase letter")
        if not re.search(r"\d", value):
            errors.append("Password must contain at least one digit")
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", value):
            errors.append("Password must contain at least one special character")
        if errors:
            raise ValidationError(f"Password Must contains {',' .join(errors)}")
        return value


class RegisterResponse(BaseModel):
    user_name: str
    email: str
    model_config = {"from_attributes": True}


class DeleteResponse(BaseModel):
    is_active: bool
    msg: str = "User deleted !!! "


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RefeshTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserDetailsResponse(BaseModel):
    user_name: str
    email: EmailStr
    is_active: bool


class LogoutResponse(BaseModel):
    msg: str = "User Logged Out !!!!"


class LogoutRequest(BaseModel):
    access_token: str
    refresh_token: str


class PasswordValidator(BaseModel):
    old_password: str
    new_password: str
