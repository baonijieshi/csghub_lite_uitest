"""
Marketplace page object (``/marketplace``).

Features:
- Models / Datasets tab switching
- Search input
- Sort dropdown
- Framework filter (All / GGUF / SafeTensors)
- Grid / List view toggle
- Pagination
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from constants import Routes
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class MarketplacePage(BasePage):
    ROUTE = Routes.MARKETPLACE

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def tab_models(self) -> Locator:
        return self._page.locator("button:has-text('Models'), button:has-text('模型')").first

    @property
    def tab_datasets(self) -> Locator:
        return self._page.locator("button:has-text('Datasets'), button:has-text('数据集')").first

    @property
    def search_input(self) -> Locator:
        return self._page.locator("input[type='search'], input[placeholder*='earch'], input[placeholder*='搜索']").first

    @property
    def sort_select(self) -> Locator:
        return self._page.locator("select").first

    @property
    def framework_buttons(self) -> Locator:
        """The All / GGUF / SafeTensors filter buttons."""
        return self._page.locator("button.border, button.bg-indigo-50, button.bg-white").first.locator("..").locator("button")

    @property
    def view_toggle_buttons(self) -> Locator:
        """Grid / List view toggle."""
        return self._page.locator("button[title*='grid'], button[title*='list'], button[title*='Grid'], button[title*='List']")

    @property
    def model_cards(self) -> Locator:
        """Cards in grid view."""
        return self._page.locator("main a[href*='/marketplace/'], main div.grid > div")

    @property
    def pagination_container(self) -> Locator:
        return self._page.locator("nav[aria-label='pagination'], div.flex.gap-1").first

    @property
    def pagination_buttons(self) -> Locator:
        return self.pagination_container.locator("button")

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        return self.tab_models.is_visible() or self.tab_datasets.is_visible()

    def get_active_tab(self) -> str:
        """Return 'models' or 'datasets'."""
        if self.tab_models.is_visible():
            cls = self.tab_models.get_attribute("class") or ""
            if "bg-indigo" in cls or "font-semibold" in cls:
                return "models"
        return "datasets"

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_model_card_count(self) -> int:
        return self.model_cards.count()

    def get_model_card_titles(self) -> List[str]:
        titles = []
        for i in range(self.model_cards.count()):
            text = self.model_cards.nth(i).inner_text().strip().split("\n")[0]
            titles.append(text)
        return titles

    # ── Actions ───────────────────────────────────────────────────────────────

    def switch_tab(self, tab: str) -> None:
        """Switch to 'models' or 'datasets' tab."""
        if tab == "models":
            self.tab_models.click()
        elif tab == "datasets":
            self.tab_datasets.click()

    def search(self, query: str) -> None:
        self.search_input.fill(query)
        self.search_input.press("Enter")
        self._page.wait_for_load_state("networkidle")

    def set_sort(self, value: str) -> None:
        """Select a sort option (e.g. 'trending', 'likes', 'downloads')."""
        self.sort_select.select_option(value)
        self._page.wait_for_load_state("networkidle")

    def set_framework_filter(self, framework: str) -> None:
        """Click a framework filter button ('', 'gguf', 'safetensors')."""
        btn = self._page.locator(f"button:has-text('{framework}')").first
        btn.click()

    def switch_view_mode(self, mode: str) -> None:
        """Switch to 'grid' or 'list' view."""
        btn = self._page.locator(f"button[title*='{mode}'], button[title*='{mode.capitalize()}']").first
        btn.click()

    def go_to_page(self, page_num: int) -> None:
        """Click a pagination button for the given page number."""
        btn = self.pagination_container.locator(f"button:has-text('{page_num}')")
        if btn.count() > 0:
            btn.first.click()
            self._page.wait_for_load_state("networkidle")

    def go_to_next_page(self) -> None:
        """Click the next page arrow."""
        btns = self.pagination_buttons
        if btns.count() > 0:
            btns.last.click()
            self._page.wait_for_load_state("networkidle")
