"""Response schemas for health and readiness check endpoints."""

from datetime import datetime

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Payload returned by GET /health."""

    status: str = Field(examples=["ok"])
    service: str = Field(examples=["RoadPulse AI API"])
    version: str = Field(examples=["0.1.0"])
    environment: str = Field(examples=["development"])
    timestamp: datetime = Field(description="Current UTC timestamp.")


class DatabaseHealthResponse(BaseModel):
    """Payload returned by GET /health/db."""

    status: str = Field(examples=["ok"])
    database: str = Field(examples=["connected"])
    timestamp: datetime = Field(description="Current UTC timestamp.")
