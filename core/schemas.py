"""Base schemas for Pydantic models."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    """Base schema with common configuration."""

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
