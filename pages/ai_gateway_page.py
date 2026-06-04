"""
AI Gateway page object (``/ai-gateway``).

Features:
- Gateway configuration panels
- Provider management
- API keys
- Usage statistics
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from constants import Routes
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class AIGatewayPage(BasePage):
    ROUTE = Routes.AI_GATEWAY

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def gateway_content(self) -> Locator:
        return self._page.locator("main").first

    @property
    def config_sections(self) -> Locator:
        return self._page.locator("main section, main div.bg-white")

    @property
    def tab_buttons(self) -> Locator:
        """Tab navigation within the gateway page."""
        return self._page.locator("main button[role='tab'], main button.border-b-2")

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        return self.gateway_content.is_visible()

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_section_count(self) -> int:
        return self.config_sections.count()

    def get_gateway_text(self) -> str:
        return self.gateway_content.inner_text()

    def has_tab(self, tab_name: str) -> bool:
        return self.tab_buttons.locator(f":has-text('{tab_name}')").count() > 0

    # ── Actions ───────────────────────────────────────────────────────────────

    def click_tab(self, tab_name: str) -> None:
        self.tab_buttons.locator(f":has-text('{tab_name}')").first.click()
