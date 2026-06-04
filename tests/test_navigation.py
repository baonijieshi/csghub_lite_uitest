"""
Global navigation and layout tests.

These tests verify the sidebar, logo, footer, and route transitions that
are shared across all pages.
"""

import pytest

from constants import NAV_ITEMS, SIDEBAR_BOTTOM_LINKS, Routes, Selectors, I18nKeys
from pages.dashboard_page import DashboardPage


@pytest.mark.smoke
class TestLayout:
    """Tests for the shared Layout component (sidebar + footer)."""

    def test_sidebar_visible_on_load(self, dashboard_page: DashboardPage):
        """Sidebar is visible when the dashboard loads."""
        assert dashboard_page.sidebar.is_visible()

    def test_logo_text(self, dashboard_page: DashboardPage):
        """Logo text reads 'CSGHub Lite'."""
        logo = dashboard_page.sidebar.get_logo_text()
        assert "CSGHub" in logo

    def test_footer_contains_opencsg(self, dashboard_page: DashboardPage):
        """Footer displays the OpenCSG copyright text."""
        footer = dashboard_page.page.locator(Selectors.FOOTER)
        assert footer.is_visible()
        text = footer.inner_text()
        assert I18nKeys.FOOTER_TEXT in text


@pytest.mark.smoke
class TestNavigation:
    """Tests for sidebar navigation links and active highlighting."""

    def test_all_main_nav_links_present(self, dashboard_page: DashboardPage):
        """All expected main nav items are rendered in the sidebar."""
        nav_items = dashboard_page.sidebar.get_nav_items()
        # Check that we have at least as many items as defined
        assert len(nav_items) >= len(NAV_ITEMS)

    @pytest.mark.parametrize(
        "path",
        [item["path"] for item in NAV_ITEMS],
        ids=[item["key"] for item in NAV_ITEMS],
    )
    def test_click_nav_navigates_to_route(self, dashboard_page: DashboardPage, path: str):
        """Clicking a nav link updates the URL to the expected route."""
        dashboard_page.sidebar.click_nav(path)
        dashboard_page.page.wait_for_load_state("networkidle")
        assert dashboard_page.page.url.rstrip("/").endswith(path.rstrip("/")) or path == "/"

    @pytest.mark.parametrize(
        "path",
        [item["path"] for item in NAV_ITEMS],
        ids=[item["key"] for item in NAV_ITEMS],
    )
    def test_active_nav_highlighted(self, dashboard_page: DashboardPage, path: str):
        """After navigating, the corresponding nav link gets the active class."""
        dashboard_page.sidebar.click_nav(path)
        dashboard_page.page.wait_for_load_state("networkidle")
        assert dashboard_page.sidebar.is_nav_active(path)

    def test_settings_link_navigates(self, dashboard_page: DashboardPage):
        """Clicking the Settings link navigates to /settings."""
        dashboard_page.sidebar.click_settings()
        dashboard_page.page.wait_for_load_state("networkidle")
        assert "/settings" in dashboard_page.page.url

    def test_pricing_link_navigates(self, dashboard_page: DashboardPage):
        """Clicking the Pricing link navigates to /pricing."""
        dashboard_page.sidebar.click_pricing()
        dashboard_page.page.wait_for_load_state("networkidle")
        assert "/pricing" in dashboard_page.page.url

    def test_help_link_opens_external(self, dashboard_page: DashboardPage):
        """Help link points to the external OpenCSG documentation."""
        help_link = dashboard_page.sidebar.help_link
        href = help_link.get_attribute("href") or ""
        assert "opencsg.com" in href
