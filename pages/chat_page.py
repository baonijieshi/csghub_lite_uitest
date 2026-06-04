"""
Chat page object (``/chat``).

Features:
- Conversation sidebar (new / search / list)
- Model selector
- Message input + send button
- Chat settings panel (temperature / top_p / max_tokens)
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from constants import Routes
from pages.base_page import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Locator


class ChatPage(BasePage):
    ROUTE = Routes.CHAT

    # ── Locators: sidebar ─────────────────────────────────────────────────────

    @property
    def conversation_sidebar(self) -> Locator:
        """The left panel listing conversations."""
        return self._page.locator("div.flex.flex-col").first

    @property
    def new_conversation_button(self) -> Locator:
        return self._page.locator(
            "button:has-text('New'), button:has-text('新建'), button:has-text('Create')"
        ).first

    @property
    def conversation_search_input(self) -> Locator:
        return self._page.locator("input[placeholder*='Search'], input[placeholder*='搜索']").first

    @property
    def conversation_items(self) -> Locator:
        return self._page.locator("div.flex.flex-col a, div.flex.flex-col div[role='button']")

    # ── Locators: chat area ───────────────────────────────────────────────────

    @property
    def model_selector(self) -> Locator:
        return self._page.locator("select, div.relative button").first

    @property
    def message_input(self) -> Locator:
        return self._page.locator("textarea").first

    @property
    def send_button(self) -> Locator:
        return self._page.locator(
            "button[type='submit'], button:has(svg)"
        ).last

    @property
    def chat_messages(self) -> Locator:
        """All rendered chat message bubbles."""
        return self._page.locator("div[class*='prose'], div[class*='message']")

    # ── Locators: settings panel ──────────────────────────────────────────────

    @property
    def settings_toggle(self) -> Locator:
        return self._page.locator(
            "button:has-text('Settings'), button:has-text('设置'), "
            "button[title*='setting'], button[title*='Setting']"
        ).first

    @property
    def settings_panel(self) -> Locator:
        """The collapsible settings panel with sliders."""
        return self._page.locator("div:has(> label), div.flex.flex-col.gap-4").first

    @property
    def sidebar_toggle(self) -> Locator:
        """Button to show/hide the conversation sidebar."""
        return self._page.locator(
            "button[title*='sidebar'], button[title*='Sidebar']"
        ).first

    # ── State ─────────────────────────────────────────────────────────────────

    def is_page_loaded(self) -> bool:
        return self.message_input.is_visible()

    def is_sidebar_visible(self) -> bool:
        return self.conversation_sidebar.is_visible()

    def is_settings_panel_visible(self) -> bool:
        return self.settings_panel.is_visible()

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_conversation_count(self) -> int:
        return self.conversation_items.count()

    def get_message_count(self) -> int:
        return self.chat_messages.count()

    def get_input_text(self) -> str:
        return self.message_input.input_value()

    # ── Actions ───────────────────────────────────────────────────────────────

    def create_conversation(self) -> None:
        self.new_conversation_button.click()

    def search_conversations(self, query: str) -> None:
        self.conversation_search_input.fill(query)

    def select_model(self, model_name: str) -> None:
        """Open model selector and choose *model_name*."""
        selector = self.model_selector
        tag = selector.evaluate("el => el.tagName").lower()
        if tag == "select":
            selector.select_option(label=model_name)
        else:
            selector.click()
            self._page.locator(f"div:has-text('{model_name}')").last.click()

    def type_message(self, text: str) -> None:
        self.message_input.fill(text)

    def send_message(self, text: str) -> None:
        self.message_input.fill(text)
        self.send_button.click()

    def toggle_settings(self) -> None:
        self.settings_toggle.click()

    def toggle_sidebar(self) -> None:
        self.sidebar_toggle.click()
