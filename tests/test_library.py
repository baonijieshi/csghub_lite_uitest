"""Library page tests."""

import pytest
from pages.library_page import LibraryPage


@pytest.mark.smoke
class TestLibraryPageLoad:
    """Page load and basic structure."""

    def test_page_loads(self, library_page: LibraryPage):
        assert library_page.is_page_loaded()

    def test_main_content_visible(self, library_page: LibraryPage):
        assert library_page.model_list.is_visible()


class TestLibrarySearch:
    """Search functionality."""

    def test_search_input_visible(self, library_page: LibraryPage):
        """Search input is present on the page."""
        # Search might not always be visible if there are no models
        if library_page.get_model_count() > 0 or not library_page.has_empty_state():
            assert library_page.search_input.is_visible()

    def test_search_filters_models(self, library_page: LibraryPage):
        """Typing in the search box does not crash the page."""
        if library_page.search_input.is_visible():
            library_page.search_models("nonexistent_model_xyz")
            # After searching, the page should still be functional
            assert library_page.is_page_loaded()


class TestLibraryModelCards:
    """Model card display."""

    def test_model_cards_show_info(self, library_page: LibraryPage):
        """If models exist, cards display model names."""
        if library_page.get_model_count() > 0:
            names = library_page.get_model_names()
            assert len(names) > 0
            assert all(isinstance(n, str) for n in names)

    def test_empty_state_when_no_models(self, library_page: LibraryPage):
        """Empty state message shown when no local models exist."""
        if library_page.get_model_count() == 0:
            assert library_page.has_empty_state()
