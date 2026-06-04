"""
Dashboard page object (``/``).

Sections:
- Resource Utilisation (CPU / RAM / GPU cards)
- Active Models table
- Live Logs panel
- API Info modal dialog
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from components.dialog import BaseDialog
from constants import Routes, Selectors
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class ApiInfoDialog(BaseDialog):
    """The modal shown when clicking 'API Info' on a running model."""

    def get_curl_block(self) -> str:
        """Return the content of the cURL code block."""
        blocks = self.panel.locator("pre")
        if blocks.count() > 0:
            return blocks.first.inner_text()
        return ""

    def copy_code(self, index: int = 0) -> None:
        """Click the copy button for the code block at *index*."""
        copy_btns = self.panel.locator("button:has-text('Copy')")
        if copy_btns.count() > index:
            copy_btns.nth(index).click()


class DashboardPage(BasePage):
    ROUTE = Routes.DASHBOARD

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def resource_section(self) -> Locator:
        return self._page.locator("section").first

    @property
    def resource_cards(self) -> Locator:
        """The three circular progress indicators (CPU / RAM / GPU)."""
        return self._page.locator("section").first.locator(".flex.items-center.gap-5")

    @property
    def cpu_card(self) -> Locator:
        return self.resource_cards.nth(0)

    @property
    def ram_card(self) -> Locator:
        return self.resource_cards.nth(1)

    @property
    def gpu_card(self) -> Locator:
        return self.resource_cards.nth(2)

    @property
    def active_models_section(self) -> Locator:
        return self._page.locator("section").nth(1)

    @property
    def running_models_table(self) -> Locator:
        return self.active_models_section.locator("table")

    @property
    def no_models_message(self) -> Locator:
        return self.active_models_section.locator(Selectors.EMPTY_STATE_TEXT)

    @property
    def logs_section(self) -> Locator:
        return self._page.locator("section").nth(2)

    @property
    def log_container(self) -> Locator:
        return self.logs_section.locator("div.bg-gray-900")

    @property
    def clear_logs_button(self) -> Locator:
        return self.logs_section.locator("button").last

    @property
    def streaming_indicator(self) -> Locator:
        """The green/grey dot showing streaming status."""
        return self.logs_section.locator("span.w-2.h-2")

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        return self.resource_cards.count() >= 3

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_resource_card_count(self) -> int:
        return self.resource_cards.count()

    def get_running_model_names(self) -> List[str]:
        """Return names of all currently running models."""
        if self.running_models_table.count() == 0:
            return []
        rows = self.running_models_table.locator("tbody tr")
        names = []
        for i in range(rows.count()):
            name_cell = rows.nth(i).locator("td").first.locator("div.font-medium")
            names.append(name_cell.inner_text())
        return names

    def has_running_models(self) -> bool:
        return self.running_models_table.count() > 0

    def get_log_lines(self) -> List[str]:
        lines = self.log_container.locator("div")
        result = []
        for i in range(lines.count()):
            result.append(lines.nth(i).inner_text())
        return result

    def is_streaming(self) -> bool:
        """Return True if the streaming indicator is green."""
        cls = self.streaming_indicator.get_attribute("class") or ""
        return "bg-green-400" in cls

    # ── Actions ───────────────────────────────────────────────────────────────

    def clear_logs(self) -> None:
        self.clear_logs_button.click()

    def click_api_info(self, model_name: str) -> ApiInfoDialog:
        """Click the 'API Info' link for the given model."""
        link = self.active_models_section.locator(
            f"span:has-text('API Info'), span:has-text('API信息')"
        ).first
        link.click()
        return ApiInfoDialog(self._page)

    def unload_model(self, model_name: str) -> None:
        """Click the Unload button for the given model row."""
        row = self.running_models_table.locator(f"tr:has-text('{model_name}')")
        row.locator("button").click()
