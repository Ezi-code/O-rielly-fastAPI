"""Blog models."""

import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.dialects.postgresql import UUID

from blogs.model_enums import BlogStatus
from core.database import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy.orm import relationship


def utcnow() -> datetime:
    """Get current UTC time."""
    return datetime.now(timezone.utc)


class Blog(Base):
    """Blog post model."""

    __tablename__ = "blogs"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, nullable=False, default=uuid.uuid4
    )
    title: Mapped[str] = mapped_column(String(200), nullable=False, index=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[BlogStatus] = mapped_column(
        Enum(BlogStatus), nullable=False, default=BlogStatus.DRAFT
    )
    author_id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=utcnow, onupdate=utcnow, nullable=False
    )

    author = relationship("User", backref="blogs")

    def __repr__(self) -> str:
        return f"<Post: {self.title}>"


class BlogComments(Base):
    """Blog post comments."""

    __tablename__ = "post_comments"

    id = Column(
        UUID(as_uuid=True), primary_key=True, nullable=False, default=uuid.uuid4
    )
    post_id = Column(UUID(as_uuid=True), ForeignKey("blogs.id"), nullable=False)
    comment = Column(Text, nullable=False)
    author = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=utcnow, nullable=False)
    updated_at = Column(DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    post = relationship("Blog", backref="comments")


class BlogCommentReply(Base):
    """Post comment reply."""

    __tablename__ = "post_comment_replies"
    id = Column(
        UUID(as_uuid=True), primary_key=True, nullable=False, default=uuid.uuid4
    )
    comment_id = Column(
        UUID(as_uuid=True), ForeignKey("post_comments.id"), nullable=False
    )
    reply = Column(Text, nullable=False)
    author = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=utcnow, nullable=False)
    updated_at = Column(DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    comment = relationship("BlogComments", backref="replies")
