"""
Sidebar navigation component.

Encapsulates the ``<aside>`` element that appears on every page (except
AIAppShell which has no layout wrapper).  All navigation interactions go
through this component so that selector changes are isolated here.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from constants import NAV_ITEMS, SIDEBAR_BOTTOM_LINKS, Selectors

if TYPE_CHECKING:
    from playwright.sync_api import Locator, Page


class Sidebar:
    """Page Object component for the left-hand sidebar."""

    def __init__(self, page: Page) -> None:
        self._page = page

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def root(self) -> Locator:
        return self._page.locator(Selectors.SIDEBAR)

    @property
    def logo_image(self) -> Locator:
        return self._page.locator(Selectors.SIDEBAR_LOGO_IMG)

    @property
    def logo_text(self) -> Locator:
        return self._page.locator(Selectors.SIDEBAR_LOGO_TEXT)

    @property
    def nav_links(self) -> Locator:
        return self._page.locator(Selectors.NAV_LINKS)

    @property
    def settings_link(self) -> Locator:
        return self._page.locator(Selectors.SETTINGS_LINK)

    @property
    def pricing_link(self) -> Locator:
        return self._page.locator(Selectors.PRICING_LINK)

    @property
    def help_link(self) -> Locator:
        return self._page.locator(Selectors.HELP_LINK)

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_logo_text(self) -> str:
        return self.logo_text.inner_text()

    def get_nav_items(self) -> List[str]:
        """Return visible text of every main nav link."""
        return self.nav_links.all_inner_texts()

    def get_active_nav_text(self) -> str:
        """Return the text of the currently highlighted nav link."""
        active = self._page.locator(Selectors.NAV_ACTIVE_LINK)
        return active.first.inner_text()

    def is_nav_active(self, path: str) -> bool:
        """Check whether the nav link for *path* has the active highlight."""
        link = self._page.locator(f"aside nav a[href='{path}']")
        cls = link.get_attribute("class") or ""
        return "bg-indigo-50" in cls

    def is_visible(self) -> bool:
        return self.root.is_visible()

    # ── Actions ───────────────────────────────────────────────────────────────

    def click_nav(self, path: str) -> None:
        """Click the sidebar link that points to *path*."""
        # Search in both main nav and bottom links
        all_links = NAV_ITEMS + SIDEBAR_BOTTOM_LINKS
        for item in all_links:
            if item["path"] == path:
                self._page.locator(f"aside a[href='{path}']").click()
                return
        raise ValueError(f"No sidebar link found for path: {path}")

    def click_settings(self) -> None:
        self.settings_link.click()

    def click_pricing(self) -> None:
        self.pricing_link.click()

    def click_help(self) -> None:
        """Click the external Help link (opens in new tab)."""
        self.help_link.click()
