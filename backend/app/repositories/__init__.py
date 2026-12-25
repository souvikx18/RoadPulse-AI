"""Data access repositories package."""

from app.repositories.base import BaseRepository
from app.repositories.complaint import ComplaintRepository
from app.repositories.detection import DetectionRepository
from app.repositories.inspection import InspectionRepository
from app.repositories.maintenance_prediction import MaintenancePredictionRepository
from app.repositories.road_segment import RoadSegmentRepository
from app.repositories.user import UserRepository

__all__ = [
    "BaseRepository",
    "ComplaintRepository",
    "DetectionRepository",
    "InspectionRepository",
    "MaintenancePredictionRepository",
    "RoadSegmentRepository",
    "UserRepository",
]
