"""Blog schemas for request/response validation."""

from uuid import UUID
from core.schemas import BaseSchema

from pydantic import BaseModel, Field, ConfigDict


class PostCreateUpdate(BaseModel):
    """Base post schema."""

    title: str = Field(min_length=5, max_length=200)
    content: str = Field(min_length=10)

    model_config = ConfigDict(from_attributes=True)


class Post(PostCreateUpdate):
    """Schema for post output."""

    title: str
    content: str
    author_id: UUID | None = None

    model_config = ConfigDict(from_attributes=True)


class PostCommentCreate(BaseModel):
    """Schema for creating a post comment (input only)."""

    comment: str = Field(min_length=1)


class PostComment(BaseSchema):
    """Post comment schema (output)."""

    post_id: UUID
    comment: str
    author: UUID

    model_config = ConfigDict(from_attributes=True)


class PostCommentReplyCreate(BaseModel):
    """Schema for creating a post comment reply (input only)."""

    reply: str = Field(min_length=1)


class PostCommentReply(BaseSchema):
    """Post comment reply schema (output)."""

    comment_id: UUID
    reply: str
    author: UUID

    model_config = ConfigDict(from_attributes=True)
