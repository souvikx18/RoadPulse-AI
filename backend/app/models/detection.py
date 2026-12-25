"""AI defect detection ORM model with PostGIS Point geometry."""

from typing import TYPE_CHECKING, Any

from geoalchemy2 import Geometry
from sqlalchemy import JSON, Enum, Float, ForeignKey, Integer
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.enums import DefectSeverity, DefectType
from app.models.mixins import TimestampMixin

if TYPE_CHECKING:
    from app.models.complaint import Complaint
    from app.models.inspection import Inspection


class Detection(TimestampMixin, Base):
    """Individual road defect detected during an inspection."""

    __tablename__ = "detections"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    inspection_id: Mapped[int] = mapped_column(
        ForeignKey("inspections.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    defect_type: Mapped[DefectType] = mapped_column(
        Enum(DefectType, name="defect_type", native_enum=False, length=64),
        index=True,
        nullable=False,
    )
    confidence: Mapped[float] = mapped_column(Float, nullable=False)
    severity: Mapped[DefectSeverity] = mapped_column(
        Enum(DefectSeverity, name="defect_severity", native_enum=False, length=32),
        index=True,
        nullable=False,
    )
    bbox_json: Mapped[dict[str, Any] | None] = mapped_column(
        JSONB().with_variant(JSON(), "sqlite"),
        nullable=True,
    )
    location: Mapped[object | None] = mapped_column(
        Geometry(geometry_type="POINT", srid=4326, spatial_index=True),
        nullable=True,
    )
    frame_index: Mapped[int | None] = mapped_column(Integer, nullable=True)

    inspection: Mapped["Inspection"] = relationship(back_populates="detections")
    complaints: Mapped[list["Complaint"]] = relationship(back_populates="detection")
