"""Repository for Inspection records."""

from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.enums import InspectionStatus
from app.models.inspection import Inspection
from app.repositories.base import BaseRepository


class InspectionRepository(BaseRepository[Inspection]):
    """Data access helpers for inspection sessions."""

    def __init__(self, db: Session) -> None:
        super().__init__(db, Inspection)

    def list_by_status(
        self,
        status: InspectionStatus,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> Sequence[Inspection]:
        """List inspections filtered by processing status."""
        stmt = (
            select(Inspection)
            .where(Inspection.status == status)
            .order_by(Inspection.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        return self.db.scalars(stmt).all()

    def list_by_road_segment(
        self,
        road_segment_id: int,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> Sequence[Inspection]:
        """List inspections linked to a specific road segment."""
        stmt = (
            select(Inspection)
            .where(Inspection.road_segment_id == road_segment_id)
            .order_by(Inspection.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        return self.db.scalars(stmt).all()
