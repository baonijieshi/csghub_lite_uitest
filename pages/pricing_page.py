"""
Pricing page object (``/pricing``).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from constants import Routes
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class PricingPage(BasePage):
    ROUTE = Routes.PRICING

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def content(self) -> Locator:
        return self._page.locator("main").first

    @property
    def pricing_cards(self) -> Locator:
        return self._page.locator("main div.bg-white, main section")

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        return self.content.is_visible()

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_content_text(self) -> str:
        return self.content.inner_text()

    def get_card_count(self) -> int:
        return self.pricing_cards.count()
