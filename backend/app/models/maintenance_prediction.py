"""Predictive maintenance risk-score ORM model."""

from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Date, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.mixins import TimestampMixin

if TYPE_CHECKING:
    from app.models.road_segment import RoadSegment


class MaintenancePrediction(TimestampMixin, Base):
    """Predicted maintenance urgency and action for a road segment."""

    __tablename__ = "maintenance_predictions"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    road_segment_id: Mapped[int] = mapped_column(
        ForeignKey("road_segments.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    risk_score: Mapped[float] = mapped_column(Float, nullable=False)
    recommended_action: Mapped[str] = mapped_column(Text, nullable=False)
    predicted_due_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    model_version: Mapped[str] = mapped_column(String(64), nullable=False)

    road_segment: Mapped["RoadSegment"] = relationship(
        back_populates="maintenance_predictions",
    )
