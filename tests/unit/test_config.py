"""Unit tests for configuration module."""

from app.core.config import settings


def test_settings_loaded() -> None:
    """Test that settings are loaded correctly."""
    assert settings.PROJECT_NAME == "FastAPI ML Template"
    assert settings.API_V1_STR == "/api/v1"
    assert settings.VERSION is not None
