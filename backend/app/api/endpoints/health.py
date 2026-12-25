"""Health check endpoints for liveness and database readiness verification."""

from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, status

from app.core.config import get_settings
from app.core.database import check_database_connection
from app.schemas.health import DatabaseHealthResponse, HealthResponse

router = APIRouter(tags=["Health"])


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Service health check",
)
def health_check() -> HealthResponse:
    """Return basic service status and runtime metadata."""
    settings = get_settings()
    return HealthResponse(
        status="ok",
        service=settings.app_name,
        version=settings.app_version,
        environment=settings.environment,
        timestamp=datetime.now(timezone.utc),
    )


@router.get(
    "/health/db",
    response_model=DatabaseHealthResponse,
    summary="Supabase database readiness check",
)
def database_health_check() -> DatabaseHealthResponse:
    """Verify connectivity to the configured Supabase database."""
    ok, detail = check_database_connection()
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Supabase database unavailable: {detail}",
        )
    return DatabaseHealthResponse(
        status="ok",
        database=detail,
        timestamp=datetime.now(timezone.utc),
    )
