"""User models."""

import uuid
from datetime import datetime, timezone

from annotated_types import BaseMetadata
from sqlalchemy import Column, String, DateTime, ForeignKey, Boolean
from sqlalchemy.dialects import postgresql
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from settings.database import Base

from core.models import BaseModel


def utcnow() -> datetime:
    """Get current UTC time."""
    return datetime.now(timezone.utc)


class User(BaseModel):
    """User model."""

    username = Column(String, unique=True, nullable=False, index=True)
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)

    def __repr__(self):
        return f"<User {self.username}>"


class UserSession(Base):
    """User session model for token management."""

    __tablename__ = "user_sessions"

    id = Column(
        UUID(as_uuid=True), primary_key=True, nullable=False, default=uuid.uuid4
    )
    jti = Column(String(36), unique=True, nullable=False, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=utcnow, nullable=False)
    expires_at = Column(DateTime, nullable=False)
    revoked = Column(Boolean, default=False, nullable=False)


class UserProfile(BaseModel):
    """user profile model."""

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id", name="user_account"),
        nullable=False,
    )
    user = relationship("User", lazy="joined")
    profile_picture = Column(String(500), nullable=True)
    address = Column(String(500), nullable=True)
