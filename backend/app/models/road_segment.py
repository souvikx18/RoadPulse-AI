"""Road segment ORM model with PostGIS LineString geometry."""

from typing import TYPE_CHECKING

from geoalchemy2 import Geometry
from sqlalchemy import Float, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.mixins import TimestampMixin

if TYPE_CHECKING:
    from app.models.inspection import Inspection
    from app.models.maintenance_prediction import MaintenancePrediction


class RoadSegment(TimestampMixin, Base):
    """Named road stretch tracked for inspections and predictive maintenance."""

    __tablename__ = "road_segments"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    code: Mapped[str] = mapped_column(String(64), unique=True, index=True, nullable=False)
    geometry: Mapped[object | None] = mapped_column(
        Geometry(geometry_type="LINESTRING", srid=4326, spatial_index=True),
        nullable=True,
    )
    surface_type: Mapped[str | None] = mapped_column(String(64), nullable=True)
    length_m: Mapped[float | None] = mapped_column(Float, nullable=True)

    inspections: Mapped[list["Inspection"]] = relationship(
        back_populates="road_segment",
    )
    maintenance_predictions: Mapped[list["MaintenancePrediction"]] = relationship(
        back_populates="road_segment",
        cascade="all, delete-orphan",
    )
