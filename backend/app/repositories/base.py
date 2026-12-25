"""Generic SQLAlchemy repository base class."""

from collections.abc import Sequence
from typing import Any, Generic, TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import Base

ModelT = TypeVar("ModelT", bound=Base)


class BaseRepository(Generic[ModelT]):
    """Provides common CRUD operations for a SQLAlchemy ORM model."""

    def __init__(self, db: Session, model: type[ModelT]) -> None:
        self.db = db
        self.model = model

    def get_by_id(self, record_id: int) -> ModelT | None:
        """Fetch a single record by primary key."""
        return self.db.get(self.model, record_id)

    def list_all(self, *, offset: int = 0, limit: int = 100) -> Sequence[ModelT]:
        """List records with simple offset/limit pagination."""
        stmt = select(self.model).offset(offset).limit(limit)
        return self.db.scalars(stmt).all()

    def create(self, obj: ModelT) -> ModelT:
        """Persist a new ORM model instance."""
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, obj: ModelT, updates: dict[str, Any]) -> ModelT:
        """Update attributes on an existing ORM model instance."""
        for field, value in updates.items():
            setattr(obj, field, value)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def delete(self, obj: ModelT) -> None:
        """Delete an existing ORM model instance."""
        self.db.delete(obj)
        self.db.commit()
