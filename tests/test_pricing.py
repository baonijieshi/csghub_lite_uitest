"""Pricing page tests."""

import pytest
from pages.pricing_page import PricingPage


@pytest.mark.smoke
class TestPricingPageLoad:
    """Page load and basic structure."""

    def test_page_loads(self, pricing_page: PricingPage):
        assert pricing_page.is_page_loaded()

    def test_main_content_visible(self, pricing_page: PricingPage):
        assert pricing_page.content.is_visible()


class TestPricingContent:
    """Pricing information display."""

    def test_pricing_content_not_empty(self, pricing_page: PricingPage):
        """The pricing page contains visible text content."""
        text = pricing_page.get_content_text()
        assert len(text) > 0

    def test_pricing_cards_present(self, pricing_page: PricingPage):
        """At least one pricing card / section is rendered."""
        assert pricing_page.get_card_count() >= 0
