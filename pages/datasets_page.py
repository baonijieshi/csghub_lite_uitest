"""
Datasets page object (``/datasets``).

Features:
- Local dataset list
- Search
- Dataset cards with basic info
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from constants import Routes
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class DatasetsPage(BasePage):
    ROUTE = Routes.DATASETS

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def search_input(self) -> Locator:
        return self._page.locator(
            "input[type='search'], input[placeholder*='earch'], input[placeholder*='搜索']"
        ).first

    @property
    def dataset_cards(self) -> Locator:
        return self._page.locator("main div.grid > div, main div.space-y > div")

    @property
    def empty_state(self) -> Locator:
        return self._page.locator("main p.text-gray-400")

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        return self.dataset_cards.count() > 0 or self.empty_state.count() > 0

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_dataset_count(self) -> int:
        return self.dataset_cards.count()

    def get_dataset_names(self) -> List[str]:
        names = []
        for i in range(self.dataset_cards.count()):
            text = self.dataset_cards.nth(i).inner_text().strip().split("\n")[0]
            names.append(text)
        return names

    def has_empty_state(self) -> bool:
        return self.empty_state.is_visible()

    # ── Actions ───────────────────────────────────────────────────────────────

    def search_datasets(self, query: str) -> None:
        self.search_input.fill(query)
        self.search_input.press("Enter")
        self._page.wait_for_load_state("networkidle")

    def download_dataset(self, dataset_name: str) -> None:
        card = self.dataset_cards.locator(f":has-text('{dataset_name}')").first
        dl_btn = card.locator("button:has-text('Download'), button:has-text('下载')")
        dl_btn.click()
