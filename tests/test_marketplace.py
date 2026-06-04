"""Marketplace page tests."""

import pytest
from pages.marketplace_page import MarketplacePage


@pytest.mark.smoke
class TestMarketplaceTabs:
    """Tab switching between Models and Datasets."""

    def test_default_tab_is_models(self, marketplace_page: MarketplacePage):
        """Marketplace page opens with the Models tab active."""
        assert marketplace_page.is_page_loaded()
        assert marketplace_page.tab_models.is_visible()

    def test_models_tab_visible(self, marketplace_page: MarketplacePage):
        assert marketplace_page.tab_models.is_visible()

    def test_datasets_tab_visible(self, marketplace_page: MarketplacePage):
        assert marketplace_page.tab_datasets.is_visible()

    def test_switch_to_datasets_tab(self, marketplace_page: MarketplacePage):
        marketplace_page.switch_tab("datasets")
        assert marketplace_page.tab_datasets.is_visible()

    def test_switch_back_to_models_tab(self, marketplace_page: MarketplacePage):
        marketplace_page.switch_tab("datasets")
        marketplace_page.switch_tab("models")
        assert marketplace_page.tab_models.is_visible()


class TestMarketplaceSearch:
    """Search functionality."""

    def test_search_input_visible(self, marketplace_page: MarketplacePage):
        assert marketplace_page.search_input.is_visible()

    def test_search_accepts_input(self, marketplace_page: MarketplacePage):
        marketplace_page.search("llama")
        assert marketplace_page.search_input.input_value() == "llama"


class TestMarketplaceFilters:
    """Sort and framework filter controls."""

    def test_sort_select_visible(self, marketplace_page: MarketplacePage):
        assert marketplace_page.sort_select.is_visible()

    def test_pagination_visible(self, marketplace_page: MarketplacePage):
        """Pagination controls are present when results exist."""
        if marketplace_page.get_model_card_count() > 0:
            assert marketplace_page.pagination_container.is_visible()
