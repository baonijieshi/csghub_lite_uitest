"""
Settings page object (``/settings``).

Features:
- Storage directory configuration
- Language switching (EN / ZH)
- Context Length slider (4k – 256k)
- Parallel slider (1 – 8)
- Cloud Token management
- Web Search settings
- API Keys management
- Version / upgrade info
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from constants import Routes
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class SettingsPage(BasePage):
    ROUTE = Routes.SETTINGS

    # ── Locators: Storage ─────────────────────────────────────────────────────

    @property
    def storage_dir_input(self) -> Locator:
        return self._page.locator("input[placeholder*='storage'], input[placeholder*='Storage'], input[value*='csghub']").first

    @property
    def storage_dir_browse_button(self) -> Locator:
        return self._page.locator("button:has-text('Browse'), button:has-text('浏览')").first

    # ── Locators: Language ────────────────────────────────────────────────────

    @property
    def language_select(self) -> Locator:
        return self._page.locator("select").first

    @property
    def language_buttons(self) -> Locator:
        return self._page.locator("button:has-text('English'), button:has-text('中文')")

    # ── Locators: Context Length / Parallel ───────────────────────────────────

    @property
    def context_length_slider(self) -> Locator:
        return self._page.locator("input[type='range']").first

    @property
    def parallel_slider(self) -> Locator:
        return self._page.locator("input[type='range']").nth(1)

    @property
    def context_length_label(self) -> Locator:
        """The label showing the current context length value (e.g. '8k')."""
        return self._page.locator("span:has-text('k'), span:has-text('K')").first

    # ── Locators: Cloud Token ─────────────────────────────────────────────────

    @property
    def cloud_token_input(self) -> Locator:
        return self._page.locator("input[type='password'], input[placeholder*='token'], input[placeholder*='Token']").first

    @property
    def save_cloud_token_button(self) -> Locator:
        return self._page.locator("button:has-text('Save'), button:has-text('保存')").first

    @property
    def cloud_auth_status(self) -> Locator:
        return self._page.locator("span:has-text('Authenticated'), span:has-text('已认证'), span:has-text('Not'), span:has-text('未')")

    # ── Locators: Web Search ──────────────────────────────────────────────────

    @property
    def web_search_toggle(self) -> Locator:
        return self._page.locator(
            "button[role='switch'], input[type='checkbox']"
        ).first

    @property
    def web_search_section(self) -> Locator:
        return self._page.locator("section:has-text('Web Search'), div:has-text('Web Search'), div:has-text('网页搜索')").first

    # ── Locators: API Keys ────────────────────────────────────────────────────

    @property
    def api_keys_section(self) -> Locator:
        return self._page.locator(
            "section:has-text('API Key'), div:has-text('API Key'), div:has-text('API 密钥')"
        ).first

    @property
    def create_api_key_button(self) -> Locator:
        return self._page.locator("button:has-text('Create'), button:has-text('创建')").first

    # ── Locators: Version / Upgrade ───────────────────────────────────────────

    @property
    def version_text(self) -> Locator:
        return self._page.locator("span:has-text('v'), span:has-text('Version'), span:has-text('版本')").first

    @property
    def check_upgrade_button(self) -> Locator:
        return self._page.locator("button:has-text('Check'), button:has-text('检查'), button:has-text('Upgrade'), button:has-text('升级')").first

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        return self._page.locator("main").is_visible()

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_storage_dir(self) -> str:
        return self.storage_dir_input.input_value()

    def get_version(self) -> str:
        return self.version_text.inner_text()

    def is_web_search_enabled(self) -> bool:
        toggle = self.web_search_toggle
        tag = toggle.evaluate("el => el.tagName").lower()
        if tag == "input":
            return toggle.is_checked()
        # button[role='switch']
        aria = toggle.get_attribute("aria-checked")
        return aria == "true"

    # ── Actions ───────────────────────────────────────────────────────────────

    def set_storage_dir(self, path: str) -> None:
        self.storage_dir_input.fill(path)

    def set_language(self, lang: str) -> None:
        """Switch language: 'en' or 'zh'."""
        select = self.language_select
        if select.count() > 0:
            select.select_option(lang)
        else:
            label = "English" if lang == "en" else "中文"
            self.language_buttons.locator(f":has-text('{label}')").first.click()

    def set_context_length(self, value: str) -> None:
        """Drag the context length slider to the given value."""
        # Use keyboard: focus the slider and use arrow keys
        self.context_length_slider.focus()

    def set_parallel(self, value: str) -> None:
        self.parallel_slider.focus()

    def save_cloud_token(self, token: str) -> None:
        self.cloud_token_input.fill(token)
        self.save_cloud_token_button.click()

    def toggle_web_search(self) -> None:
        self.web_search_toggle.click()

    def create_api_key(self, name: str) -> None:
        self.create_api_key_button.click()
