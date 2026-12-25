"""Inspection session ORM model."""

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.enums import InspectionStatus
from app.models.mixins import TimestampMixin

if TYPE_CHECKING:
    from app.models.complaint import Complaint
    from app.models.detection import Detection
    from app.models.road_segment import RoadSegment
    from app.models.user import User


class Inspection(TimestampMixin, Base):
    """Uploaded image/video road inspection session."""

    __tablename__ = "inspections"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    road_segment_id: Mapped[int | None] = mapped_column(
        ForeignKey("road_segments.id", ondelete="SET NULL"),
        index=True,
        nullable=True,
    )
    uploaded_by: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        index=True,
        nullable=True,
    )
    media_path: Mapped[str] = mapped_column(String(512), nullable=False)
    status: Mapped[InspectionStatus] = mapped_column(
        Enum(InspectionStatus, name="inspection_status", native_enum=False, length=32),
        default=InspectionStatus.PENDING,
        index=True,
        nullable=False,
    )
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    captured_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    road_segment: Mapped["RoadSegment | None"] = relationship(back_populates="inspections")
    uploader: Mapped["User | None"] = relationship(back_populates="inspections")
    detections: Mapped[list["Detection"]] = relationship(
        back_populates="inspection",
        cascade="all, delete-orphan",
    )
    complaints: Mapped[list["Complaint"]] = relationship(
        back_populates="inspection",
        cascade="all, delete-orphan",
    )
