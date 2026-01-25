from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, EmailStr, field_validator


class UserSchema(BaseModel):
    username: str
    email: EmailStr
    password: str

    @field_validator('username')
    def username_min_length(cls, v):
        if len(v.strip()) < 3:
            raise ValueError('The username must be at least 3 characters')
        return v.strip()

    @field_validator('password')
    def password_min_length(cls, v):
        if len(v.strip()) < 6:
            raise ValueError('The password must be at least 6 characters')
        return v.strip()


class UserUpdateSchema(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None

    @field_validator('username')
    def username_min_length(cls, v):
        if len(v.strip()) < 3:
            raise ValueError('The username must be at least 3 characters')
        return v.strip()

    @field_validator('password')
    def password_min_length(cls, v):
        if len(v.strip()) < 6:
            raise ValueError('The password must be at least 6 characters')
        return v.strip()


class UserPublicSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    email: EmailStr
    created_at: datetime
    updated_at: datetime


class UserListPublicSchema(BaseModel):
    users: List[UserPublicSchema]
    offset: int
    limit: int
