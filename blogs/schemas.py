"""Blog schemas for request/response validation."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class PostBase(BaseModel):
    """Base post schema."""

    title: str = Field(min_length=5, max_length=200)
    content: str = Field(min_length=10)


class PostCreate(PostBase):
    """Schema for creating a post."""

    pass


class PostUpdate(BaseModel):
    """Schema for updating a post."""

    title: str | None = Field(default=None, min_length=5, max_length=200)
    content: str | None = Field(default=None, min_length=10)


class Post(PostBase):
    """Schema for post output."""

    id: UUID
    author_id: UUID | None = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class PostComment(BaseModel):
    """Post comment schema."""

    id: UUID
    post_id: UUID
    comment: str
    author: UUID
    created_at: datetime
    updated_at: datetime

    model_config = {"form_attributes": True}


class PostCommentReply(BaseModel):
    """Post comment reply schema."""

    id: UUID
    comment_id: UUID
    reply: str
    author: UUID
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
