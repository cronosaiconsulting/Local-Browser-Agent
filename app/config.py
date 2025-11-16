"""Configuration management for the browser agent."""

from pydantic_settings import BaseSettings
from typing import Literal


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Server settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # Browser settings
    DEFAULT_BROWSER: Literal["chromium", "firefox", "webkit"] = "chromium"
    HEADLESS: bool = True

    # Timeout settings (in milliseconds)
    DEFAULT_TIMEOUT: int = 30000
    NAVIGATION_TIMEOUT: int = 30000

    # Screenshot settings
    SCREENSHOT_QUALITY: int = 80
    MAX_SCREENSHOT_WIDTH: int = 1920
    MAX_SCREENSHOT_HEIGHT: int = 1080

    # Security settings
    ALLOW_DOWNLOADS: bool = False
    JAVASCRIPT_ENABLED: bool = True

    # Performance settings
    MAX_CONCURRENT_SESSIONS: int = 5

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
