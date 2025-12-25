"""Logging configuration using structlog for JSON output and context management."""

import logging
import sys

import structlog
from structlog.types import Processor

from app.core.config import settings


def setup_logging() -> None:
    """Configure structured logging (JSON) for the application.

    This setup configures both the standard Python logging library and structlog
    to output logs in JSON format. It ensures that Uvicorn/FastAPI internal logs
    are also formatted consistently.

    The logging pipeline:
    1. Structlog processors add context (request_id, timestamps, etc.)
    2. Standard logging intercepts uvicorn logs
    3. Everything outputs to stdout as JSON for easy parsing
    """
    # 1. Define shared processors
    shared_processors: list[Processor] = [
        structlog.contextvars.merge_contextvars,  # Merge context vars (Request ID)
        structlog.stdlib.add_logger_name,  # Add logger name
        structlog.stdlib.add_log_level,  # Add log level
        structlog.processors.TimeStamper(fmt="iso", utc=True),  # UTC timestamps
        structlog.processors.StackInfoRenderer(),  # Stack traces on exceptions
        structlog.processors.format_exc_info,  # Format exceptions
        structlog.processors.UnicodeDecoder(),  # Ensure proper encoding
    ]

    # 2. Configure Structlog
    structlog.configure(
        processors=shared_processors
        + [
            structlog.stdlib.ProcessorFormatter.wrap_for_formatter,
        ],
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )

    # 3. Configure Standard Logging
    formatter = structlog.stdlib.ProcessorFormatter(
        foreign_pre_chain=shared_processors,
        processors=[
            structlog.stdlib.ProcessorFormatter.remove_processors_meta,
            structlog.processors.JSONRenderer(),
        ],
    )

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(formatter)

    # Root logger
    root_logger = logging.getLogger()
    root_logger.handlers = [handler]
    root_logger.setLevel(settings.LOG_LEVEL)

    # Uvicorn loggers interception
    for _logger_name in ["uvicorn", "uvicorn.access", "uvicorn.error"]:
        _logger = logging.getLogger(_logger_name)
        _logger.handlers = [handler]
        _logger.propagate = False

    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)
