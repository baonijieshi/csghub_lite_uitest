"""
Download progress panel component.

Encapsulates the ``DownloadProgressPanel`` overlay that may appear on
Marketplace, Library, and Datasets pages when a download is in progress.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from playwright.sync_api import Locator, Page


class DownloadPanel:
    """Page Object component for the global download progress panel."""

    # The panel is rendered inside a fixed-position div at the bottom of the viewport
    _PANEL_SELECTOR = "div.fixed.bottom-0"

    def __init__(self, page: Page) -> None:
        self._page = page

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def panel(self) -> Locator:
        return self._page.locator(self._PANEL_SELECTOR)

    @property
    def is_visible(self) -> bool:
        return self.panel.is_visible()

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_status_text(self) -> str:
        """Return the current status text shown in the panel."""
        return self.panel.inner_text()

    def get_progress_text(self) -> str:
        """Return the progress percentage text if present."""
        progress = self.panel.locator("span:has-text('%')")
        if progress.count() > 0:
            return progress.first.inner_text()
        return ""

    # ── Actions ───────────────────────────────────────────────────────────────

    def cancel(self) -> None:
        """Click the cancel / close button on the download panel."""
        cancel_btn = self.panel.locator("button").last
        if cancel_btn.is_visible():
            cancel_btn.click()
