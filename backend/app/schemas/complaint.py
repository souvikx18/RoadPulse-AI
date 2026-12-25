"""Pydantic schemas for municipal complaint payloads."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import ComplaintPriority, ComplaintStatus


class ComplaintBase(BaseModel):
    inspection_id: int
    detection_id: int | None = None
    title: str = Field(max_length=255)
    description: str
    priority: ComplaintPriority = ComplaintPriority.MEDIUM


class ComplaintCreate(ComplaintBase):
    pass


class ComplaintRead(ComplaintBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: ComplaintStatus
    submitted_at: datetime | None
    resolved_at: datetime | None
    created_at: datetime
    updated_at: datetime
