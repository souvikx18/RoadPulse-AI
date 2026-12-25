"""FastAPI application entrypoint for RoadPulse AI."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_v1_router, root_router
from app.core.config import get_settings


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    settings = get_settings()

    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description=(
            "Backend API foundation for RoadPulse — AI-Powered Road Inspection, "
            "Complaint Generation & Predictive Maintenance System."
        ),
        debug=settings.debug,
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Mount root operational routes (includes GET /health).
    application.include_router(root_router)

    # Future versioned domain routes will mount under settings.api_v1_prefix.
    application.include_router(api_v1_router, prefix=settings.api_v1_prefix)

    return application


app = create_app()
