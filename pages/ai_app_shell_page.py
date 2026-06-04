"""
AI App Shell page object (``/ai-apps/shell``).

Note: This page is rendered without the Layout wrapper (no sidebar).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from constants import Routes
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class AIAppShellPage(BasePage):
    ROUTE = Routes.AI_APP_SHELL

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def shell_content(self) -> Locator:
        return self._page.locator("body").first

    @property
    def terminal_area(self) -> Locator:
        return self._page.locator("div.terminal, div[class*='terminal'], pre").first

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        return self.shell_content.is_visible()

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_shell_content_text(self) -> str:
        return self.shell_content.inner_text()
