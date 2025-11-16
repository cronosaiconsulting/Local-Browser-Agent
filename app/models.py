"""Pydantic models for API request/response schemas."""

from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, Dict, Any, List, Literal


class NavigateRequest(BaseModel):
    """Request model for navigating to a URL."""
    url: HttpUrl
    wait_until: Literal["load", "domcontentloaded", "networkidle"] = "load"
    timeout: Optional[int] = None


class ScreenshotRequest(BaseModel):
    """Request model for taking screenshots."""
    url: HttpUrl
    full_page: bool = False
    wait_until: Literal["load", "domcontentloaded", "networkidle"] = "load"
    viewport_width: int = 1280
    viewport_height: int = 720
    timeout: Optional[int] = None


class ClickRequest(BaseModel):
    """Request model for clicking elements."""
    url: HttpUrl
    selector: str
    wait_for_selector: bool = True
    timeout: Optional[int] = None


class FillFormRequest(BaseModel):
    """Request model for filling form fields."""
    url: HttpUrl
    fields: Dict[str, str] = Field(..., description="Mapping of CSS selectors to values")
    submit_selector: Optional[str] = None
    timeout: Optional[int] = None


class ExtractDataRequest(BaseModel):
    """Request model for extracting data from pages."""
    url: HttpUrl
    selectors: Dict[str, str] = Field(..., description="Mapping of keys to CSS selectors")
    wait_until: Literal["load", "domcontentloaded", "networkidle"] = "load"
    timeout: Optional[int] = None


class ExecuteScriptRequest(BaseModel):
    """Request model for executing JavaScript."""
    url: HttpUrl
    script: str
    timeout: Optional[int] = None


class BrowserSession(BaseModel):
    """Browser session information."""
    session_id: str
    browser_type: str
    created_at: str
    active: bool


class NavigateResponse(BaseModel):
    """Response model for navigation operations."""
    success: bool
    url: str
    title: Optional[str] = None
    status_code: Optional[int] = None
    error: Optional[str] = None


class ScreenshotResponse(BaseModel):
    """Response model for screenshot operations."""
    success: bool
    screenshot: Optional[str] = Field(None, description="Base64-encoded screenshot")
    error: Optional[str] = None


class ClickResponse(BaseModel):
    """Response model for click operations."""
    success: bool
    url: Optional[str] = None
    title: Optional[str] = None
    error: Optional[str] = None


class FillFormResponse(BaseModel):
    """Response model for form fill operations."""
    success: bool
    url: Optional[str] = None
    title: Optional[str] = None
    error: Optional[str] = None


class ExtractDataResponse(BaseModel):
    """Response model for data extraction."""
    success: bool
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class ScriptExecutionResponse(BaseModel):
    """Response model for script execution."""
    success: bool
    result: Optional[Any] = None
    error: Optional[str] = None


class HealthResponse(BaseModel):
    """Response model for health check."""
    status: str
    version: str
    active_sessions: int
