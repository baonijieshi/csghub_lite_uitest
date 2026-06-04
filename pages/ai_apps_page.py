"""
AI Apps page object (``/ai-apps``).

Features:
- App list with install status
- Install / uninstall / start actions
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from constants import Routes
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class AIAppsPage(BasePage):
    ROUTE = Routes.AI_APPS

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def app_cards(self) -> Locator:
        return self._page.locator("main div.grid > div, main div.bg-white")

    @property
    def app_names(self) -> Locator:
        return self._page.locator("main h3, main h4")

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        return self.app_cards.count() > 0 or self._page.locator("main").is_visible()

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_app_count(self) -> int:
        return self.app_cards.count()

    def get_app_titles(self) -> List[str]:
        titles = []
        for i in range(self.app_names.count()):
            titles.append(self.app_names.nth(i).inner_text().strip())
        return titles

    def is_app_installed(self, app_name: str) -> bool:
        card = self.app_cards.locator(f":has-text('{app_name}')").first
        text = card.inner_text()
        return "installed" in text.lower() or "已安装" in text

    # ── Actions ───────────────────────────────────────────────────────────────

    def install_app(self, app_name: str) -> None:
        card = self.app_cards.locator(f":has-text('{app_name}')").first
        card.locator("button:has-text('Install'), button:has-text('安装')").click()

    def uninstall_app(self, app_name: str) -> None:
        card = self.app_cards.locator(f":has-text('{app_name}')").first
        card.locator("button:has-text('Uninstall'), button:has-text('卸载')").click()

    def start_app(self, app_name: str) -> None:
        card = self.app_cards.locator(f":has-text('{app_name}')").first
        card.locator("button:has-text('Start'), button:has-text('启动'), button:has-text('Open'), button:has-text('打开')").click()
