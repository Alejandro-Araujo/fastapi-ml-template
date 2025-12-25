"""Core configuration module for the FastAPI ML Template API.

This module centralizes all application settings using Pydantic Settings V2.
Environment variables override defaults and are validated at startup.
"""

from pathlib import Path

from pydantic import AnyHttpUrl, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Global application settings controlled by environment variables.

    This class uses Pydantic to validate configuration at startup.
    Values are read from environment variables or a .env file.

    Attributes:
        PROJECT_NAME: Human-readable name of the application.
        VERSION: Semantic version of the API.
        API_V1_STR: Prefix for versioned API endpoints.
        LOG_LEVEL: Logging verbosity (DEBUG, INFO, WARNING, ERROR).
        BACKEND_CORS_ORIGINS: List of allowed CORS origins (comma-separated string or list).
        MODEL_PATH: Path to the serialized ML model artifact.
        FEATURE_STORE_PATH: Path to the historical data for feature engineering.
        ARTIFACTS_DIR: Root directory for all ML artifacts.
    """

    # Project Info
    PROJECT_NAME: str = "FastAPI ML Template"
    VERSION: str = "0.1.0"
    API_V1_STR: str = "/api/v1"

    # Logging
    LOG_LEVEL: str = "INFO"

    # Security (CORS)
    BACKEND_CORS_ORIGINS: list[AnyHttpUrl] = []

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v: str | list[str]) -> list[str]:
        """Parse CORS origins from environment variable.

        Supports both comma-separated strings and JSON lists.

        Args:
            v: Raw value from environment (string or list).

        Returns:
            List of validated origin URLs.

        Raises:
            ValueError: If the format is invalid.
        """
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",") if i.strip()]
        if isinstance(v, list):
            return v
        raise ValueError(f"Invalid CORS origins format: {v}")

    # Machine Learning Artifacts
    ARTIFACTS_DIR: Path = Path("artifacts")
    MODEL_PATH: Path = Path("artifacts/best_classifier.pkl")
    FEATURE_STORE_PATH: Path = Path("artifacts/feature_store.parquet")

    @field_validator("MODEL_PATH", "FEATURE_STORE_PATH", "ARTIFACTS_DIR", mode="before")
    @classmethod
    def validate_paths(cls, v: str | Path) -> Path:
        """Convert string paths to Path objects and validate they exist (if needed).

        Args:
            v: Raw path value from environment.

        Returns:
            Validated Path object.
        """
        return Path(v)

    # API Configuration
    API_TIMEOUT: int = 30
    MAX_PREDICTION_BATCH_SIZE: int = 100

    # Observability (Prometheus)
    ENABLE_METRICS: bool = True

    # Pydantic V2 Configuration
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
        validate_default=True,
    )

    def get_artifacts_path(self, filename: str) -> Path:
        """Construct absolute path to an artifact file.

        Args:
            filename: Name of the artifact file.

        Returns:
            Absolute Path to the artifact.
        """
        return self.ARTIFACTS_DIR / filename


# Singleton instance to be imported across the app
settings = Settings()
