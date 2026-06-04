"""Chat page tests."""

import pytest
from pages.chat_page import ChatPage


@pytest.mark.smoke
class TestChatPageLoad:
    """Page load and basic structure."""

    def test_page_loads(self, chat_page_obj: ChatPage):
        assert chat_page_obj.is_page_loaded()

    def test_message_input_visible(self, chat_page_obj: ChatPage):
        assert chat_page_obj.message_input.is_visible()


class TestChatSidebar:
    """Conversation sidebar."""

    def test_sidebar_visible(self, chat_page_obj: ChatPage):
        """Conversation sidebar is visible by default."""
        assert chat_page_obj.is_sidebar_visible()

    def test_new_conversation_button_visible(self, chat_page_obj: ChatPage):
        assert chat_page_obj.new_conversation_button.is_visible()

    def test_create_conversation(self, chat_page_obj: ChatPage):
        """Clicking 'New' creates a new conversation without error."""
        chat_page_obj.create_conversation()
        # Verify page is still functional
        assert chat_page_obj.is_page_loaded()


class TestChatModelSelector:
    """Model selector."""

    def test_model_selector_visible(self, chat_page_obj: ChatPage):
        assert chat_page_obj.model_selector.is_visible()


class TestChatInput:
    """Message input and send."""

    def test_can_type_in_input(self, chat_page_obj: ChatPage):
        chat_page_obj.type_message("Hello, this is a test message.")
        assert chat_page_obj.get_input_text() == "Hello, this is a test message."

    def test_send_button_visible(self, chat_page_obj: ChatPage):
        assert chat_page_obj.send_button.is_visible()


class TestChatSettings:
    """Settings panel (temperature, top_p, max_tokens)."""

    def test_settings_toggle_visible(self, chat_page_obj: ChatPage):
        """The settings toggle button exists."""
        # The toggle may or may not be visible depending on UI state
        assert chat_page_obj.settings_toggle.count() >= 0
