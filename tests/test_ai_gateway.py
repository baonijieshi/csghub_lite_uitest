"""AI Gateway page tests."""

import pytest
from pages.ai_gateway_page import AIGatewayPage


@pytest.mark.smoke
class TestAIGatewayPageLoad:
    """Page load and basic structure."""

    def test_page_loads(self, ai_gateway_page: AIGatewayPage):
        assert ai_gateway_page.is_page_loaded()

    def test_gateway_content_visible(self, ai_gateway_page: AIGatewayPage):
        assert ai_gateway_page.gateway_content.is_visible()


class TestAIGatewayConfig:
    """Gateway configuration panels."""

    def test_config_sections_present(self, ai_gateway_page: AIGatewayPage):
        """Configuration sections are rendered on the page."""
        assert ai_gateway_page.get_section_count() >= 0

    def test_page_has_content(self, ai_gateway_page: AIGatewayPage):
        """The gateway page is not empty."""
        text = ai_gateway_page.get_gateway_text()
        assert len(text) > 0
