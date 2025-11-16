"""FastAPI server for the browser automation agent."""

import logging
from contextlib import asynccontextmanager
from typing import Dict, Any

from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from .browser_agent import BrowserAgent
from .config import settings
from .models import (
    NavigateRequest,
    NavigateResponse,
    ScreenshotRequest,
    ScreenshotResponse,
    ClickRequest,
    ClickResponse,
    FillFormRequest,
    FillFormResponse,
    ExtractDataRequest,
    ExtractDataResponse,
    ExecuteScriptRequest,
    ScriptExecutionResponse,
    HealthResponse,
)
from . import __version__

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Global browser agent instance
browser_agent = BrowserAgent()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle."""
    logger.info("Starting Local Browser Agent...")
    await browser_agent.initialize()
    logger.info(f"Server started on {settings.HOST}:{settings.PORT}")
    yield
    logger.info("Shutting down Local Browser Agent...")
    await browser_agent.shutdown()


# Create FastAPI application
app = FastAPI(
    title="Local Browser Agent",
    description="Self-hosted browser automation service using Playwright",
    version=__version__,
    lifespan=lifespan,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", response_model=Dict[str, str])
async def root():
    """Root endpoint with API information."""
    return {
        "name": "Local Browser Agent",
        "version": __version__,
        "description": "Self-hosted browser automation service",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        version=__version__,
        active_sessions=browser_agent.get_active_sessions_count()
    )


@app.post("/navigate", response_model=NavigateResponse)
async def navigate(request: NavigateRequest):
    """
    Navigate to a URL and return page information.

    Args:
        request: Navigation request containing URL and options

    Returns:
        NavigateResponse with page information
    """
    try:
        result = await browser_agent.navigate(
            url=str(request.url),
            wait_until=request.wait_until,
            timeout=request.timeout,
            browser_type=settings.DEFAULT_BROWSER
        )
        return NavigateResponse(**result)
    except Exception as e:
        logger.error(f"Navigation endpoint error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@app.post("/screenshot", response_model=ScreenshotResponse)
async def take_screenshot(request: ScreenshotRequest):
    """
    Take a screenshot of a URL.

    Args:
        request: Screenshot request containing URL and options

    Returns:
        ScreenshotResponse with base64-encoded screenshot
    """
    try:
        viewport = {
            "width": request.viewport_width,
            "height": request.viewport_height
        }

        result = await browser_agent.take_screenshot(
            url=str(request.url),
            full_page=request.full_page,
            wait_until=request.wait_until,
            viewport=viewport,
            timeout=request.timeout,
            browser_type=settings.DEFAULT_BROWSER
        )
        return ScreenshotResponse(**result)
    except Exception as e:
        logger.error(f"Screenshot endpoint error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@app.post("/click", response_model=ClickResponse)
async def click_element(request: ClickRequest):
    """
    Navigate to a URL and click an element.

    Args:
        request: Click request containing URL, selector, and options

    Returns:
        ClickResponse with operation result
    """
    try:
        result = await browser_agent.click_element(
            url=str(request.url),
            selector=request.selector,
            wait_for_selector=request.wait_for_selector,
            timeout=request.timeout,
            browser_type=settings.DEFAULT_BROWSER
        )
        return ClickResponse(**result)
    except Exception as e:
        logger.error(f"Click endpoint error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@app.post("/fill-form", response_model=FillFormResponse)
async def fill_form(request: FillFormRequest):
    """
    Fill form fields on a page.

    Args:
        request: Form fill request containing URL, fields, and options

    Returns:
        FillFormResponse with operation result
    """
    try:
        result = await browser_agent.fill_form(
            url=str(request.url),
            fields=request.fields,
            submit_selector=request.submit_selector,
            timeout=request.timeout,
            browser_type=settings.DEFAULT_BROWSER
        )
        return FillFormResponse(**result)
    except Exception as e:
        logger.error(f"Form fill endpoint error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@app.post("/extract", response_model=ExtractDataResponse)
async def extract_data(request: ExtractDataRequest):
    """
    Extract data from a page using CSS selectors.

    Args:
        request: Extract request containing URL, selectors, and options

    Returns:
        ExtractDataResponse with extracted data
    """
    try:
        result = await browser_agent.extract_data(
            url=str(request.url),
            selectors=request.selectors,
            wait_until=request.wait_until,
            timeout=request.timeout,
            browser_type=settings.DEFAULT_BROWSER
        )
        return ExtractDataResponse(**result)
    except Exception as e:
        logger.error(f"Extract endpoint error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@app.post("/execute", response_model=ScriptExecutionResponse)
async def execute_script(request: ExecuteScriptRequest):
    """
    Execute JavaScript on a page.

    Args:
        request: Script execution request containing URL, script, and options

    Returns:
        ScriptExecutionResponse with execution result
    """
    try:
        result = await browser_agent.execute_script(
            url=str(request.url),
            script=request.script,
            timeout=request.timeout,
            browser_type=settings.DEFAULT_BROWSER
        )
        return ScriptExecutionResponse(**result)
    except Exception as e:
        logger.error(f"Execute script endpoint error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=False,
        log_level="info"
    )
