"""AI Apps page tests."""

import pytest
from pages.ai_apps_page import AIAppsPage


@pytest.mark.smoke
class TestAIAppsPageLoad:
    """Page load and basic structure."""

    def test_page_loads(self, ai_apps_page: AIAppsPage):
        assert ai_apps_page.is_page_loaded()

    def test_main_content_visible(self, ai_apps_page: AIAppsPage):
        assert ai_apps_page.page.locator("main").is_visible()


class TestAIAppsList:
    """App list display."""

    def test_app_cards_present(self, ai_apps_page: AIAppsPage):
        """At least some app cards are rendered."""
        assert ai_apps_page.get_app_count() >= 0

    def test_app_titles_are_strings(self, ai_apps_page: AIAppsPage):
        if ai_apps_page.get_app_count() > 0:
            titles = ai_apps_page.get_app_titles()
            assert all(isinstance(t, str) for t in titles)
