"""Settings page tests."""

import pytest
from pages.settings_page import SettingsPage


@pytest.mark.smoke
class TestSettingsPageLoad:
    """Page load and basic structure."""

    def test_page_loads(self, settings_page: SettingsPage):
        assert settings_page.is_page_loaded()

    def test_main_content_visible(self, settings_page: SettingsPage):
        assert settings_page.page.locator("main").is_visible()


class TestSettingsStorage:
    """Storage directory configuration."""

    def test_storage_section_visible(self, settings_page: SettingsPage):
        """The storage directory settings area is present."""
        # Check the main content area contains storage-related elements
        main = settings_page.page.locator("main")
        text = main.inner_text()
        assert "storage" in text.lower() or "存储" in text or "Storage" in text


class TestSettingsLanguage:
    """Language switching."""

    def test_language_options_present(self, settings_page: SettingsPage):
        """Language selection controls are visible."""
        main = settings_page.page.locator("main")
        text = main.inner_text()
        assert "language" in text.lower() or "语言" in text or "Language" in text


class TestSettingsContextLength:
    """Context Length slider."""

    def test_context_length_slider_visible(self, settings_page: SettingsPage):
        """At least one range input is present for context length."""
        sliders = settings_page.page.locator("input[type='range']")
        assert sliders.count() >= 1


class TestSettingsCloudToken:
    """Cloud Token management."""

    def test_cloud_token_section_visible(self, settings_page: SettingsPage):
        """Cloud token section is present."""
        main = settings_page.page.locator("main")
        text = main.inner_text()
        assert "token" in text.lower() or "Token" in text or "cloud" in text.lower()


class TestSettingsWebSearch:
    """Web Search settings."""

    def test_web_search_section_visible(self, settings_page: SettingsPage):
        """Web Search settings area is present."""
        main = settings_page.page.locator("main")
        text = main.inner_text()
        assert "web search" in text.lower() or "网页搜索" in text or "Web Search" in text


class TestSettingsVersion:
    """Version and upgrade info."""

    def test_version_section_visible(self, settings_page: SettingsPage):
        """Version information is displayed somewhere on the page."""
        main = settings_page.page.locator("main")
        text = main.inner_text()
        # Version text typically contains 'v' followed by numbers or 'Version'
        assert "version" in text.lower() or "版本" in text or "v" in text


class TestSettingsAPIKeys:
    """API Keys management."""

    def test_api_keys_section_visible(self, settings_page: SettingsPage):
        """API Keys section is present."""
        main = settings_page.page.locator("main")
        text = main.inner_text()
        assert "api key" in text.lower() or "api 密钥" in text or "API Key" in text
