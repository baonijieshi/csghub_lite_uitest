"""
Library page object (``/library``).

Features:
- Local model list
- Search / filter
- Model cards with name, size, format
- Delete model action
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from constants import Routes
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class LibraryPage(BasePage):
    ROUTE = Routes.LIBRARY

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def search_input(self) -> Locator:
        return self._page.locator(
            "input[type='search'], input[placeholder*='earch'], input[placeholder*='搜索']"
        ).first

    @property
    def model_list(self) -> Locator:
        """Container holding model cards / rows."""
        return self._page.locator("main").first

    @property
    def model_cards(self) -> Locator:
        return self._page.locator("main a[href*='/library/detail/'], main div.grid > div, main div.space-y > div")

    @property
    def empty_state(self) -> Locator:
        return self._page.locator("main p.text-gray-400")

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        # The library page shows either model cards or an empty state
        return self.model_cards.count() > 0 or self.empty_state.count() > 0

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_model_count(self) -> int:
        return self.model_cards.count()

    def get_model_names(self) -> List[str]:
        names = []
        for i in range(self.model_cards.count()):
            text = self.model_cards.nth(i).inner_text().strip().split("\n")[0]
            names.append(text)
        return names

    def has_empty_state(self) -> bool:
        return self.empty_state.is_visible()

    # ── Actions ───────────────────────────────────────────────────────────────

    def search_models(self, query: str) -> None:
        self.search_input.fill(query)
        self.search_input.press("Enter")
        self._page.wait_for_load_state("networkidle")

    def delete_model(self, model_name: str) -> None:
        """Click the delete button for the given model."""
        card = self.model_cards.locator(f":has-text('{model_name}')").first
        del_btn = card.locator("button:has-text('Delete'), button:has-text('删除')")
        del_btn.click()

    def click_model(self, model_name: str) -> None:
        card = self.model_cards.locator(f":has-text('{model_name}')").first
        card.click()
