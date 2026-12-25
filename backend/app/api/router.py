"""Central API router registration."""

from fastapi import APIRouter

from app.api.endpoints import health

# Root-level operational routes (e.g., GET /health).
root_router = APIRouter()
root_router.include_router(health.router)

# Future versioned API routes (/api/v1/...) will be registered here.
api_v1_router = APIRouter()
