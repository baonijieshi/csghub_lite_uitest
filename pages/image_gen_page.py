"""
Image Generation page object (``/images``).

Features:
- Model selector
- Prompt input
- Generation parameters (size, steps, etc.)
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from constants import Routes
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class ImageGenPage(BasePage):
    ROUTE = Routes.IMAGES

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def model_selector(self) -> Locator:
        return self._page.locator("select, div.relative button").first

    @property
    def prompt_input(self) -> Locator:
        return self._page.locator("textarea").first

    @property
    def generate_button(self) -> Locator:
        return self._page.locator(
            "button:has-text('Generate'), button:has-text('生成')"
        ).first

    @property
    def params_section(self) -> Locator:
        """Area containing size, steps, seed, etc."""
        return self._page.locator("main div.bg-white").first

    @property
    def image_results(self) -> Locator:
        return self._page.locator("main img")

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        return self.prompt_input.is_visible()

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_prompt_text(self) -> str:
        return self.prompt_input.input_value()

    def get_result_count(self) -> int:
        return self.image_results.count()

    # ── Actions ───────────────────────────────────────────────────────────────

    def select_model(self, model_name: str) -> None:
        selector = self.model_selector
        tag = selector.evaluate("el => el.tagName").lower()
        if tag == "select":
            selector.select_option(label=model_name)
        else:
            selector.click()
            self._page.locator(f"div:has-text('{model_name}')").last.click()

    def enter_prompt(self, text: str) -> None:
        self.prompt_input.fill(text)

    def set_param(self, label: str, value: str) -> None:
        """Set a generation parameter by its label text."""
        field = self.params_section.locator(f"label:has-text('{label}') + *")
        if field.count() > 0:
            tag = field.first.evaluate("el => el.tagName").lower()
            if tag == "input":
                field.first.fill(value)
            elif tag == "select":
                field.first.select_option(value)

    def generate(self, prompt: str) -> None:
        self.enter_prompt(prompt)
        self.generate_button.click()
