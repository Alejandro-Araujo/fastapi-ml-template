"""Health check endpoints for monitoring and liveness probes."""

import structlog
from fastapi import APIRouter

from app.core.config import settings

router = APIRouter()
logger = structlog.get_logger(__name__)


@router.get("/")
async def health_check() -> dict[str, str]:
    """Basic health check endpoint.

    Returns:
        dict: Status message indicating API is operational.
    """
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
    }


@router.get("/ready")
async def readiness_check() -> dict[str, str]:
    """Readiness probe for Kubernetes/Docker orchestration.

    This endpoint should check if all dependencies (model, DB, etc.) are loaded.

    Returns:
        dict: Readiness status.
    """
    # TODO: Add model loaded check in Phase 2
    return {"status": "ready"}
