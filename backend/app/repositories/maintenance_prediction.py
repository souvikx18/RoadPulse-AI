"""Repository for MaintenancePrediction records."""

from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.maintenance_prediction import MaintenancePrediction
from app.repositories.base import BaseRepository


class MaintenancePredictionRepository(BaseRepository[MaintenancePrediction]):
    """Data access helpers for predictive maintenance scores."""

    def __init__(self, db: Session) -> None:
        super().__init__(db, MaintenancePrediction)

    def list_by_road_segment(
        self,
        road_segment_id: int,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> Sequence[MaintenancePrediction]:
        """List maintenance predictions for a road segment, newest first."""
        stmt = (
            select(MaintenancePrediction)
            .where(MaintenancePrediction.road_segment_id == road_segment_id)
            .order_by(MaintenancePrediction.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        return self.db.scalars(stmt).all()
