"""
Test-level conftest: provides page-object fixtures that auto-navigate.

Each fixture creates the page object, navigates to its route, and waits
for the page to be loaded before yielding it to the test.
"""

from __future__ import annotations

import pytest
from playwright.sync_api import Page

from config import Config
from pages.dashboard_page import DashboardPage
from pages.marketplace_page import MarketplacePage
from pages.library_page import LibraryPage
from pages.datasets_page import DatasetsPage
from pages.chat_page import ChatPage
from pages.image_gen_page import ImageGenPage
from pages.ai_apps_page import AIAppsPage
from pages.ai_gateway_page import AIGatewayPage
from pages.settings_page import SettingsPage
from pages.pricing_page import PricingPage


# ── Helper ────────────────────────────────────────────────────────────────────
def _make_page(page: Page, cls):
    """Instantiate a page object, navigate, and wait for load."""
    obj = cls(page)
    obj.navigate()
    obj.wait_until_loaded()
    return obj


# ── Page fixtures ─────────────────────────────────────────────────────────────
@pytest.fixture
def dashboard_page(page: Page) -> DashboardPage:
    return _make_page(page, DashboardPage)


@pytest.fixture
def marketplace_page(page: Page) -> MarketplacePage:
    return _make_page(page, MarketplacePage)


@pytest.fixture
def library_page(page: Page) -> LibraryPage:
    return _make_page(page, LibraryPage)


@pytest.fixture
def datasets_page(page: Page) -> DatasetsPage:
    return _make_page(page, DatasetsPage)


@pytest.fixture
def chat_page_obj(page: Page) -> ChatPage:
    """Named ``chat_page_obj`` to avoid collision with pytest-playwright's ``page``."""
    return _make_page(page, ChatPage)


@pytest.fixture
def image_gen_page(page: Page) -> ImageGenPage:
    return _make_page(page, ImageGenPage)


@pytest.fixture
def ai_apps_page(page: Page) -> AIAppsPage:
    return _make_page(page, AIAppsPage)


@pytest.fixture
def ai_gateway_page(page: Page) -> AIGatewayPage:
    return _make_page(page, AIGatewayPage)


@pytest.fixture
def settings_page(page: Page) -> SettingsPage:
    return _make_page(page, SettingsPage)


@pytest.fixture
def pricing_page(page: Page) -> PricingPage:
    return _make_page(page, PricingPage)
