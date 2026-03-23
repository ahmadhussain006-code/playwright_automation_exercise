"""
Base page class for the Playwright automation framework.
"""

from __future__ import annotations

from pathlib import Path

from playwright.sync_api import Locator, Page

from utils.config import TIMEOUT
from utils.logger import get_logger


class BasePage:
    """
    Base page containing reusable Playwright actions.
    """

    def __init__(self, page: Page) -> None:
        """
        Initialize the base page with the Playwright page object.
        """
        self.page = page
        self.logger = get_logger(__name__)

    def navigate(self, url: str) -> None:
        """
        Navigate to the given URL.
        """
        self.logger.info("Navigating to URL: %s", url)
        self.page.goto(url, wait_until="domcontentloaded")

    def wait_for_element(self, selector: str) -> Locator:
        """
        Wait for an element to become visible and return its locator.
        """
        self.logger.info("Waiting for element: %s", selector)
        locator = self.page.locator(selector)
        locator.wait_for(state="visible", timeout=TIMEOUT)
        return locator

    def click(self, selector: str) -> None:
        """
        Click an element after waiting for it.
        """
        self.logger.info("Clicking element: %s", selector)
        self.wait_for_element(selector).click()

    def fill(self, selector: str, value: str) -> None:
        """
        Fill an input field after waiting for it.
        """
        self.logger.info("Filling element: %s with value: %s", selector, value)
        self.wait_for_element(selector).fill(value)

    def get_text(self, selector: str) -> str:
        """
        Get text from an element.
        """
        self.logger.info("Getting text from element: %s", selector)
        return self.wait_for_element(selector).inner_text().strip()

    def is_visible(self, selector: str) -> bool:
        """
        Check whether an element is visible.
        """
        self.logger.info("Checking visibility of element: %s", selector)
        return self.page.locator(selector).is_visible()

    def take_screenshot(self, path: str) -> None:
        """
        Take a screenshot of the current page.
        """
        screenshot_path = Path(path)
        screenshot_path.parent.mkdir(parents=True, exist_ok=True)
        self.logger.info("Taking screenshot: %s", screenshot_path)
        self.page.screenshot(path=str(screenshot_path), full_page=True)