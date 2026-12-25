"""Pydantic schemas for predictive maintenance score payloads."""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class MaintenancePredictionBase(BaseModel):
    road_segment_id: int
    risk_score: float = Field(ge=0.0, le=100.0)
    recommended_action: str
    predicted_due_date: date | None = None
    model_version: str = Field(max_length=64)


class MaintenancePredictionCreate(MaintenancePredictionBase):
    pass


class MaintenancePredictionRead(MaintenancePredictionBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
