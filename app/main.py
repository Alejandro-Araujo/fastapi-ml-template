"""Main FastAPI application entry point."""

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from uuid import uuid4

import structlog
from asgi_correlation_id import CorrelationIdMiddleware
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import ORJSONResponse

from app.core.config import settings
from app.core.logging import setup_logging
from app.core.middleware import LoggingMiddleware

setup_logging()
logger = structlog.get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    """Lifespan events: startup and shutdown logic.

    This function runs once at startup and once at shutdown.
    Use it to load models, connect to databases, etc.
    """
    logger.info(
        "api_starting",
        version=settings.VERSION,
        log_level=settings.LOG_LEVEL,
    )

    # TODO: Load ML model here in Phase 2
    # model_loader = ModelLoader(settings.MODEL_PATH)
    # app.state.model = model_loader.load()

    yield

    logger.info("api_shutdown")


def create_application() -> FastAPI:
    """Create and configure the FastAPI application.

    Returns:
        FastAPI: Configured application instance.
    """
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
        openapi_url=f"{settings.API_V1_STR}/openapi.json",
        docs_url=f"{settings.API_V1_STR}/docs",
        redoc_url=f"{settings.API_V1_STR}/redoc",
        default_response_class=ORJSONResponse,
        lifespan=lifespan,
    )

    # 1. Middlewares
    # First: Generate Request ID
    app.add_middleware(
        CorrelationIdMiddleware,
        header_name="X-Request-ID",
        generator=lambda: uuid4().hex,
    )

    # Second: Log the request using the ID
    app.add_middleware(LoggingMiddleware)

    # Third: CORS
    if settings.BACKEND_CORS_ORIGINS:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

    # 2. Routers
    # TODO: Uncomment as we create the endpoints
    from app.api.v1.endpoints import health

    app.include_router(health.router, prefix="/health", tags=["system"])
    # app.include_router(
    #     prediction.router,
    #     prefix=f"{settings.API_V1_STR}/prediction",
    #     tags=["prediction"],
    # )

    return app


app = create_application()
