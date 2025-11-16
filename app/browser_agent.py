"""Browser automation agent using Playwright."""

import asyncio
import base64
import logging
from typing import Dict, Any, Optional, Literal
from contextlib import asynccontextmanager

from playwright.async_api import async_playwright, Browser, BrowserContext, Page, Error as PlaywrightError

from .config import settings

logger = logging.getLogger(__name__)


class BrowserAgent:
    """Manages browser automation sessions using Playwright."""

    def __init__(self):
        self.playwright = None
        self.browsers: Dict[str, Browser] = {}
        self._lock = asyncio.Lock()
        self._active_contexts = 0  # Track active browser contexts

    async def initialize(self):
        """Initialize the Playwright instance."""
        if self.playwright is None:
            self.playwright = await async_playwright().start()
            logger.info("Playwright initialized successfully")

    async def shutdown(self):
        """Shutdown all browsers and Playwright."""
        logger.info("Shutting down browser agent...")

        # Close all browsers
        for browser_type, browser in list(self.browsers.items()):
            try:
                await browser.close()
                logger.info(f"Closed browser: {browser_type}")
            except Exception as e:
                logger.error(f"Error closing browser {browser_type}: {e}")

        # Stop Playwright
        if self.playwright:
            try:
                await self.playwright.stop()
                logger.info("Playwright stopped")
            except Exception as e:
                logger.error(f"Error stopping Playwright: {e}")

        self.browsers.clear()

    async def get_browser(self, browser_type: Literal["chromium", "firefox", "webkit"] = "chromium") -> Browser:
        """Get or create a browser instance."""
        if browser_type not in self.browsers:
            async with self._lock:
                # Double-check after acquiring lock
                if browser_type not in self.browsers:
                    await self.initialize()

                    browser_launcher = getattr(self.playwright, browser_type)
                    browser = await browser_launcher.launch(
                        headless=settings.HEADLESS,
                        args=['--no-sandbox', '--disable-setuid-sandbox'] if browser_type == "chromium" else None
                    )
                    self.browsers[browser_type] = browser
                    logger.info(f"Launched {browser_type} browser")

        return self.browsers[browser_type]

    @asynccontextmanager
    async def create_context(
        self,
        browser_type: Literal["chromium", "firefox", "webkit"] = "chromium",
        viewport: Optional[Dict[str, int]] = None
    ):
        """Create a new browser context (session)."""
        browser = await self.get_browser(browser_type)

        viewport_config = viewport or {"width": 1280, "height": 720}

        context = await browser.new_context(
            viewport=viewport_config,
            java_script_enabled=settings.JAVASCRIPT_ENABLED,
            accept_downloads=settings.ALLOW_DOWNLOADS,
        )

        self._active_contexts += 1
        try:
            yield context
        finally:
            await context.close()
            self._active_contexts -= 1

    async def navigate(
        self,
        url: str,
        wait_until: Literal["load", "domcontentloaded", "networkidle"] = "load",
        timeout: Optional[int] = None,
        browser_type: Literal["chromium", "firefox", "webkit"] = "chromium"
    ) -> Dict[str, Any]:
        """Navigate to a URL and return page information."""
        try:
            async with self.create_context(browser_type=browser_type) as context:
                page = await context.new_page()

                response = await page.goto(
                    url,
                    wait_until=wait_until,
                    timeout=timeout or settings.NAVIGATION_TIMEOUT
                )

                title = await page.title()

                return {
                    "success": True,
                    "url": page.url,
                    "title": title,
                    "status_code": response.status if response else None,
                }

        except PlaywrightError as e:
            logger.error(f"Navigation error: {e}")
            return {
                "success": False,
                "url": url,
                "error": str(e)
            }
        except Exception as e:
            logger.error(f"Unexpected error during navigation: {e}")
            return {
                "success": False,
                "url": url,
                "error": f"Unexpected error: {str(e)}"
            }

    async def take_screenshot(
        self,
        url: str,
        full_page: bool = False,
        wait_until: Literal["load", "domcontentloaded", "networkidle"] = "load",
        viewport: Optional[Dict[str, int]] = None,
        timeout: Optional[int] = None,
        browser_type: Literal["chromium", "firefox", "webkit"] = "chromium"
    ) -> Dict[str, Any]:
        """Take a screenshot of a URL."""
        try:
            async with self.create_context(browser_type=browser_type, viewport=viewport) as context:
                page = await context.new_page()

                await page.goto(
                    url,
                    wait_until=wait_until,
                    timeout=timeout or settings.NAVIGATION_TIMEOUT
                )

                screenshot_bytes = await page.screenshot(
                    full_page=full_page,
                    type="png"
                )

                screenshot_base64 = base64.b64encode(screenshot_bytes).decode('utf-8')

                return {
                    "success": True,
                    "screenshot": screenshot_base64
                }

        except PlaywrightError as e:
            logger.error(f"Screenshot error: {e}")
            return {
                "success": False,
                "error": str(e)
            }
        except Exception as e:
            logger.error(f"Unexpected error during screenshot: {e}")
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}"
            }

    async def click_element(
        self,
        url: str,
        selector: str,
        wait_for_selector: bool = True,
        timeout: Optional[int] = None,
        browser_type: Literal["chromium", "firefox", "webkit"] = "chromium"
    ) -> Dict[str, Any]:
        """Navigate to URL and click an element."""
        try:
            async with self.create_context(browser_type=browser_type) as context:
                page = await context.new_page()

                await page.goto(url, timeout=timeout or settings.NAVIGATION_TIMEOUT)

                if wait_for_selector:
                    await page.wait_for_selector(selector, timeout=timeout or settings.DEFAULT_TIMEOUT)

                await page.click(selector)

                # Wait for navigation if it occurs
                try:
                    await page.wait_for_load_state("load", timeout=timeout or settings.NAVIGATION_TIMEOUT)
                except Exception:
                    # Page might not navigate, continue anyway
                    pass

                return {
                    "success": True,
                    "url": page.url,
                    "title": await page.title()
                }

        except PlaywrightError as e:
            logger.error(f"Click error: {e}")
            return {
                "success": False,
                "error": str(e)
            }
        except Exception as e:
            logger.error(f"Unexpected error during click: {e}")
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}"
            }

    async def fill_form(
        self,
        url: str,
        fields: Dict[str, str],
        submit_selector: Optional[str] = None,
        timeout: Optional[int] = None,
        browser_type: Literal["chromium", "firefox", "webkit"] = "chromium"
    ) -> Dict[str, Any]:
        """Fill form fields on a page."""
        try:
            async with self.create_context(browser_type=browser_type) as context:
                page = await context.new_page()

                await page.goto(url, timeout=timeout or settings.NAVIGATION_TIMEOUT)

                # Fill each field
                for selector, value in fields.items():
                    await page.wait_for_selector(selector, timeout=timeout or settings.DEFAULT_TIMEOUT)
                    await page.fill(selector, value)

                # Submit if selector provided
                if submit_selector:
                    await page.click(submit_selector)
                    await page.wait_for_load_state("load", timeout=timeout or settings.NAVIGATION_TIMEOUT)

                return {
                    "success": True,
                    "url": page.url,
                    "title": await page.title()
                }

        except PlaywrightError as e:
            logger.error(f"Form fill error: {e}")
            return {
                "success": False,
                "error": str(e)
            }
        except Exception as e:
            logger.error(f"Unexpected error during form fill: {e}")
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}"
            }

    async def extract_data(
        self,
        url: str,
        selectors: Dict[str, str],
        wait_until: Literal["load", "domcontentloaded", "networkidle"] = "load",
        timeout: Optional[int] = None,
        browser_type: Literal["chromium", "firefox", "webkit"] = "chromium"
    ) -> Dict[str, Any]:
        """Extract data from a page using CSS selectors."""
        try:
            async with self.create_context(browser_type=browser_type) as context:
                page = await context.new_page()

                await page.goto(
                    url,
                    wait_until=wait_until,
                    timeout=timeout or settings.NAVIGATION_TIMEOUT
                )

                extracted_data = {}

                for key, selector in selectors.items():
                    try:
                        element = await page.query_selector(selector)
                        if element:
                            # Try to get text content
                            text = await element.text_content()
                            extracted_data[key] = text.strip() if text else None
                        else:
                            extracted_data[key] = None
                    except Exception as e:
                        logger.warning(f"Error extracting '{key}' with selector '{selector}': {e}")
                        extracted_data[key] = None

                return {
                    "success": True,
                    "data": extracted_data
                }

        except PlaywrightError as e:
            logger.error(f"Data extraction error: {e}")
            return {
                "success": False,
                "error": str(e)
            }
        except Exception as e:
            logger.error(f"Unexpected error during data extraction: {e}")
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}"
            }

    async def execute_script(
        self,
        url: str,
        script: str,
        timeout: Optional[int] = None,
        browser_type: Literal["chromium", "firefox", "webkit"] = "chromium"
    ) -> Dict[str, Any]:
        """Execute JavaScript on a page."""
        try:
            async with self.create_context(browser_type=browser_type) as context:
                page = await context.new_page()

                await page.goto(url, timeout=timeout or settings.NAVIGATION_TIMEOUT)

                result = await page.evaluate(script)

                return {
                    "success": True,
                    "result": result
                }

        except PlaywrightError as e:
            logger.error(f"Script execution error: {e}")
            return {
                "success": False,
                "error": str(e)
            }
        except Exception as e:
            logger.error(f"Unexpected error during script execution: {e}")
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}"
            }

    def get_active_sessions_count(self) -> int:
        """Get the number of active browser contexts."""
        return self._active_contexts
