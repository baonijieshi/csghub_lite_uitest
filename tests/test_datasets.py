"""Datasets page tests."""

import pytest
from pages.datasets_page import DatasetsPage


@pytest.mark.smoke
class TestDatasetsPageLoad:
    """Page load and basic structure."""

    def test_page_loads(self, datasets_page: DatasetsPage):
        assert datasets_page.is_page_loaded()

    def test_main_content_visible(self, datasets_page: DatasetsPage):
        assert datasets_page.page.locator("main").is_visible()


class TestDatasetsSearch:
    """Search functionality."""

    def test_search_input_visible(self, datasets_page: DatasetsPage):
        if datasets_page.get_dataset_count() > 0 or not datasets_page.has_empty_state():
            assert datasets_page.search_input.is_visible()

    def test_search_does_not_crash(self, datasets_page: DatasetsPage):
        if datasets_page.search_input.is_visible():
            datasets_page.search_datasets("nonexistent_dataset_xyz")
            assert datasets_page.is_page_loaded()


class TestDatasetsCards:
    """Dataset card display."""

    def test_dataset_cards_show_info(self, datasets_page: DatasetsPage):
        if datasets_page.get_dataset_count() > 0:
            names = datasets_page.get_dataset_names()
            assert len(names) > 0

    def test_empty_state_when_no_datasets(self, datasets_page: DatasetsPage):
        if datasets_page.get_dataset_count() == 0:
            assert datasets_page.has_empty_state()
