"""User schemas for request/response validation."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    """Base user schema."""

    username: str = Field(min_length=3, max_length=50)
    email: EmailStr


class UserCreate(UserBase):
    """Schema for creating a user."""

    password: str = Field(min_length=8, max_length=100)


class UserUpdate(BaseModel):
    """Schema for updating a user."""

    username: str | None = Field(default=None, min_length=3, max_length=50)
    email: EmailStr | None = None
    password: str | None = Field(default=None, min_length=8, max_length=100)


class UserOut(UserBase):
    """Schema for user output."""

    id: UUID
    created_at: datetime

    model_config = {
        "from_attributes": True,
    }


class LoginRequest(BaseModel):
    """Schema for login request."""

    username: str
    password: str


class Token(BaseModel):
    """Schema for access token."""

    access_token: str
    token_type: str = "bearer"


class LoginResponse(BaseModel):
    """Schema for login response."""

    token: Token
    user: UserOut
