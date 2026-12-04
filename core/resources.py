"""Shared resources."""

from typing import Generic, TypeVar
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepo(Generic[ModelType]):
    def __init__(self, model: ModelType, db: Session) -> None:
        self.model = model
        self.db = db

    def get(self, id: UUID | None) -> ModelType | None:
        qs = self.db.execute(select(self.model).where(self.model.id == id))
        return qs.scalar_one_or_none()

    def get_all(self) -> list[ModelType]:
        qs = self.db.execute(select(self.model))
        return list(qs.scalars().all())

    def create(self, data: ModelType) -> ModelType:
        self.db.add(data)
        return data

    def delete(self, id: UUID | None) -> ModelType:
        qs = self.get(id)
        if qs:
            self.db.delete(qs)
            return qs
        return None
