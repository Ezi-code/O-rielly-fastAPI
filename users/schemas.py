"""User schemas for request/response validation."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field, HttpUrl

from core.schemas import BaseSchema


class UserCreateUpdate(BaseModel):
    """Schema for updating a user."""

    username: str | None = Field(default=None, min_length=3, max_length=50)
    email: EmailStr | None = None
    password: str | None = Field(default=None, min_length=8, max_length=100)


class UserOut(BaseSchema):
    """Schema for user output."""

    username: str
    email: EmailStr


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


class UserProfile(BaseSchema):
    """user profile schema."""

    user: UserOut
    profile_picture: HttpUrl | None = None
    address: str | None = None


class UserProfileCreate(BaseModel):
    """user profile create schema."""

    user_id: UUID
    address: str | None = None
    profile_picture: str | None = None
