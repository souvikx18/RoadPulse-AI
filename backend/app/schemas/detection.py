"""Pydantic schemas for AI defect detection payloads."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import DefectSeverity, DefectType


class DetectionBase(BaseModel):
    inspection_id: int
    defect_type: DefectType
    confidence: float = Field(ge=0.0, le=1.0)
    severity: DefectSeverity
    bbox_json: dict[str, Any] | None = None
    frame_index: int | None = Field(default=None, ge=0)


class DetectionCreate(DetectionBase):
    latitude: float | None = Field(default=None, ge=-90.0, le=90.0)
    longitude: float | None = Field(default=None, ge=-180.0, le=180.0)


class DetectionRead(DetectionBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
