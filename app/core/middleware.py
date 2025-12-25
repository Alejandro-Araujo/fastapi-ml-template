"""Middleware for request logging and context management."""

import time
from collections.abc import Awaitable, Callable

import structlog
from asgi_correlation_id import correlation_id
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

logger = structlog.get_logger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    """Middleware to log request details and execution time in JSON format.

    This middleware:
    - Binds request context (ID, path, method, IP) to all logs in this request
    - Measures request duration
    - Logs successful requests and exceptions
    """

    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Awaitable[Response]]
    ) -> Response:
        """Process the request, log metadata, and measure timing.

        Args:
            request: The incoming HTTP request.
            call_next: The function to call the next middleware/endpoint.

        Returns:
            Response: The HTTP response.
        """
        request_id = correlation_id.get() or "unknown"

        # Bind context variables for this request lifecycle
        structlog.contextvars.clear_contextvars()
        structlog.contextvars.bind_contextvars(
            request_id=request_id,
            path=request.url.path,
            method=request.method,
            client_ip=request.client.host if request.client else "unknown",
        )

        start_time = time.perf_counter()

        try:
            response = await call_next(request)

            process_time = time.perf_counter() - start_time

            logger.info(
                "request_completed",
                status_code=response.status_code,
                duration_seconds=round(process_time, 4),
            )

            response.headers["X-Process-Time"] = str(round(process_time, 4))

            return response

        except Exception as exc:
            process_time = time.perf_counter() - start_time

            # Log exception with full context
            logger.error(
                "request_failed",
                error_type=type(exc).__name__,
                error_message=str(exc),
                duration_seconds=round(process_time, 4),
                exc_info=True,
            )

            raise
