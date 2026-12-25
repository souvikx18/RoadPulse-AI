"""Repository for RoadSegment records."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.road_segment import RoadSegment
from app.repositories.base import BaseRepository


class RoadSegmentRepository(BaseRepository[RoadSegment]):
    """Data access helpers for road segments."""

    def __init__(self, db: Session) -> None:
        super().__init__(db, RoadSegment)

    def get_by_code(self, code: str) -> RoadSegment | None:
        """Fetch a road segment by its unique code."""
        stmt = select(RoadSegment).where(RoadSegment.code == code)
        return self.db.scalar(stmt)
