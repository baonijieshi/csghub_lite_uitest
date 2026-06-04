"""
Base dialog component.

Provides a common interface for all modal dialogs in the application:
- MarketplaceModelDetailDialog
- DirectoryPickerDialog
- UpgradeDialog
- ApiInfoDialog (Dashboard)
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from playwright.sync_api import Locator, Page


class BaseDialog:
    """
    Base class for modal dialogs.

    The CSGHub Lite UI renders modals as a ``div.fixed.inset-0`` overlay
    with a child ``div.bg-white`` panel.
    """

    # Selector for the modal overlay; subclasses may override for specificity.
    _OVERLAY_SELECTOR = "div.fixed.inset-0"

    def __init__(self, page: Page, overlay_selector: str | None = None) -> None:
        self._page = page
        if overlay_selector:
            self._OVERLAY_SELECTOR = overlay_selector

    # ── Locators ──────────────────────────────────────────────────────────────

    @property
    def overlay(self) -> Locator:
        return self._page.locator(self._OVERLAY_SELECTOR)

    @property
    def panel(self) -> Locator:
        """The white content panel inside the overlay."""
        return self.overlay.locator("div.bg-white").first

    @property
    def title(self) -> Locator:
        """The ``<h3>`` heading inside the dialog panel."""
        return self.panel.locator("h3").first

    # ── State ─────────────────────────────────────────────────────────────────

    @property
    def is_open(self) -> bool:
        return self.overlay.is_visible()

    @property
    def is_closed(self) -> bool:
        return not self.overlay.is_visible()

    # ── Read helpers ──────────────────────────────────────────────────────────

    def get_title(self) -> str:
        return self.title.inner_text()

    def get_body_text(self) -> str:
        return self.panel.inner_text()

    # ── Actions ───────────────────────────────────────────────────────────────

    def close_by_overlay(self) -> None:
        """Click the dimmed overlay area to close the dialog."""
        # Click at the overlay itself (outside the white panel)
        self.overlay.click(position={"x": 5, "y": 5})

    def close_by_button(self, text: str = "Close") -> None:
        """Click a button with the given *text* to close the dialog."""
        self.panel.locator(f"button:has-text('{text}')").click()

    def confirm(self) -> None:
        """Click the primary / confirm button (first indigo-coloured button)."""
        self.panel.locator("button.bg-indigo-600").first.click()

    def cancel(self) -> None:
        """Click the cancel / secondary button."""
        self.panel.locator("button:not(.bg-indigo-600)").first.click()
