"""
Library model detail page object (``/library/detail/:model``).
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from constants import Routes
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class LibraryModelDetailPage(BasePage):
    # ROUTE is dynamic: /library/detail/{model}

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def model_info_section(self) -> Locator:
        return self._page.locator("main").first

    @property
    def model_name_heading(self) -> Locator:
        return self._page.locator("main h1, main h2").first

    @property
    def file_list(self) -> Locator:
        return self._page.locator("main table, main div.space-y").first

    @property
    def file_rows(self) -> Locator:
        return self.file_list.locator("tr, div")

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        return self.model_info_section.is_visible()

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_model_name(self) -> str:
        return self.model_name_heading.inner_text()

    def get_model_info(self) -> dict:
        """Return a dict of visible key-value info pairs."""
        info: dict = {}
        pairs = self.model_info_section.locator("div.flex.justify-between, tr")
        for i in range(pairs.count()):
            text = pairs.nth(i).inner_text().strip()
            parts = text.split("\n", 1)
            if len(parts) == 2:
                info[parts[0].strip()] = parts[1].strip()
        return info

    def get_file_count(self) -> int:
        return self.file_rows.count()
