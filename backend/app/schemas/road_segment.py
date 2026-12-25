"""Pydantic schemas for road segment payloads."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class RoadSegmentBase(BaseModel):
    name: str = Field(max_length=255, examples=["MG Road Sector 4"])
    code: str = Field(max_length=64, examples=["RD-MGR-04"])
    surface_type: str | None = Field(default=None, max_length=64, examples=["asphalt"])
    length_m: float | None = Field(default=None, ge=0)


class RoadSegmentCreate(RoadSegmentBase):
    geometry_wkt: str | None = Field(
        default=None,
        description="Optional WKT LineString in SRID 4326.",
        examples=["LINESTRING(77.5946 12.9716, 77.6000 12.9750)"],
    )


class RoadSegmentRead(RoadSegmentBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
