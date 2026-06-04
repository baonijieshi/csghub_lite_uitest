"""
Abstract base class for all Page Objects.

Every page class inherits from ``BasePage`` and must implement
``is_page_loaded()`` so that fixtures can wait for the page to be ready.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import TYPE_CHECKING

from components.sidebar import Sidebar
from config import Config

if TYPE_CHECKING:
    from playwright.sync_api import Locator, Page


class BasePage(ABC):
    """
    Base class providing shared navigation, waiting, and screenshot utilities.

    Subclasses must implement ``is_page_loaded`` to define when their page is
    ready for interaction.
    """

    # Subclasses should set the route path for this page (e.g. Routes.DASHBOARD)
    ROUTE: str = "/"

    def __init__(self, page: Page) -> None:
        self._page = page
        self.sidebar = Sidebar(page)

    # ── Abstract ──────────────────────────────────────────────────────────────

    @abstractmethod
    def is_page_loaded(self) -> bool:
        """Return ``True`` when the page has finished rendering its key elements."""
        ...

    # ── Navigation ────────────────────────────────────────────────────────────

    def navigate(self, base_url: str | None = None) -> None:
        """Navigate to this page's route and wait until it is loaded."""
        url = (base_url or Config.BASE_URL).rstrip("/") + self.ROUTE
        self._page.goto(url, wait_until="domcontentloaded")
        self._page.wait_for_load_state("networkidle")

    def navigate_to(self, path: str, base_url: str | None = None) -> None:
        """Navigate to an arbitrary *path* and wait for network idle."""
        url = (base_url or Config.BASE_URL).rstrip("/") + path
        self._page.goto(url, wait_until="domcontentloaded")
        self._page.wait_for_load_state("networkidle")

    def wait_until_loaded(self, timeout: float | None = None) -> None:
        """Poll ``is_page_loaded()`` until it returns ``True``."""
        ms = (timeout if timeout is not None else Config.DEFAULT_TIMEOUT) * 1000
        self._page.wait_for_function(
            "() => document.readyState === 'complete'"
        )
        # Then poll the subclass check
        import time
        deadline = time.monotonic() + ms / 1000
        while time.monotonic() < deadline:
            if self.is_page_loaded():
                return
            time.sleep(0.2)
        raise TimeoutError(
            f"{type(self).__name__} did not load within {ms / 1000:.1f}s"
        )

    # ── Screenshot ────────────────────────────────────────────────────────────

    def take_screenshot(self, name: str) -> Path:
        """Take a screenshot and save it to the configured directory."""
        Config.ensure_artifact_dirs()
        path = Config.SCREENSHOT_DIR / f"{name}.png"
        self._page.screenshot(path=str(path), full_page=True)
        return path

    # ── Page reference ────────────────────────────────────────────────────────

    @property
    def page(self) -> Page:
        """Direct access to the underlying Playwright ``Page``."""
        return self._page

    @property
    def url(self) -> str:
        return self._page.url

    @property
    def title(self) -> str:
        return self._page.title()
