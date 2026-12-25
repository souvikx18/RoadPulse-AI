"""Pydantic schemas for request and response payloads."""

from app.schemas.complaint import ComplaintBase, ComplaintCreate, ComplaintRead
from app.schemas.detection import DetectionBase, DetectionCreate, DetectionRead
from app.schemas.health import DatabaseHealthResponse, HealthResponse
from app.schemas.inspection import InspectionBase, InspectionCreate, InspectionRead
from app.schemas.maintenance_prediction import (
    MaintenancePredictionBase,
    MaintenancePredictionCreate,
    MaintenancePredictionRead,
)
from app.schemas.road_segment import (
    RoadSegmentBase,
    RoadSegmentCreate,
    RoadSegmentRead,
)
from app.schemas.user import UserBase, UserCreate, UserRead

__all__ = [
    "ComplaintBase",
    "ComplaintCreate",
    "ComplaintRead",
    "DatabaseHealthResponse",
    "DetectionBase",
    "DetectionCreate",
    "DetectionRead",
    "HealthResponse",
    "InspectionBase",
    "InspectionCreate",
    "InspectionRead",
    "MaintenancePredictionBase",
    "MaintenancePredictionCreate",
    "MaintenancePredictionRead",
    "RoadSegmentBase",
    "RoadSegmentCreate",
    "RoadSegmentRead",
    "UserBase",
    "UserCreate",
    "UserRead",
]
