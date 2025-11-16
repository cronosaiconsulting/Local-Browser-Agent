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

    # Screenshot settings (reserved for future use)
    # Note: SCREENSHOT_QUALITY, MAX_SCREENSHOT_WIDTH, and MAX_SCREENSHOT_HEIGHT
    # are not currently enforced but reserved for future implementation
    SCREENSHOT_QUALITY: int = 80
    MAX_SCREENSHOT_WIDTH: int = 1920
    MAX_SCREENSHOT_HEIGHT: int = 1080

    # Security settings
    ALLOW_DOWNLOADS: bool = False
    JAVASCRIPT_ENABLED: bool = True

    # Performance settings (reserved for future use)
    # Note: MAX_CONCURRENT_SESSIONS is not currently enforced
    # Consider implementing semaphore-based rate limiting in production
    MAX_CONCURRENT_SESSIONS: int = 5

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
