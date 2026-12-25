"""Pydantic schemas for inspection session payloads."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import InspectionStatus


class InspectionBase(BaseModel):
    road_segment_id: int | None = None
    media_path: str = Field(max_length=512)
    notes: str | None = None
    captured_at: datetime | None = None


class InspectionCreate(InspectionBase):
    uploaded_by: int | None = None


class InspectionRead(InspectionBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    uploaded_by: int | None
    status: InspectionStatus
    created_at: datetime
    updated_at: datetime
