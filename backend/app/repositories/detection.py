"""Repository for Detection records."""

from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.detection import Detection
from app.models.enums import DefectSeverity
from app.repositories.base import BaseRepository


class DetectionRepository(BaseRepository[Detection]):
    """Data access helpers for AI-detected road defects."""

    def __init__(self, db: Session) -> None:
        super().__init__(db, Detection)

    def list_by_inspection(
        self,
        inspection_id: int,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> Sequence[Detection]:
        """List detections belonging to a single inspection."""
        stmt = (
            select(Detection)
            .where(Detection.inspection_id == inspection_id)
            .order_by(Detection.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        return self.db.scalars(stmt).all()

    def list_by_severity(
        self,
        severity: DefectSeverity,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> Sequence[Detection]:
        """List detections filtered by severity level."""
        stmt = (
            select(Detection)
            .where(Detection.severity == severity)
            .order_by(Detection.confidence.desc())
            .offset(offset)
            .limit(limit)
        )
        return self.db.scalars(stmt).all()
