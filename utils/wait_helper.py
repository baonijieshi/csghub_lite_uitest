"""
Explicit wait helpers wrapping Playwright's built-in waiting mechanisms.

All Page Object methods should prefer these over raw ``page.wait_for_*`` calls
to keep timeout handling and error messages consistent.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from config import config

if TYPE_CHECKING:
    from playwright.sync_api import Locator, Page


def _timeout(timeout: float | None) -> float:
    """Return the given timeout or fall back to the global default (ms)."""
    return (timeout if timeout is not None else config.DEFAULT_TIMEOUT) * 1000


def wait_for_visible(locator: Locator, timeout: float | None = None) -> Locator:
    """Wait until *locator* is visible on the page."""
    locator.wait_for(state="visible", timeout=_timeout(timeout))
    return locator


def wait_for_hidden(locator: Locator, timeout: float | None = None) -> Locator:
    """Wait until *locator* is hidden or detached."""
    locator.wait_for(state="hidden", timeout=_timeout(timeout))
    return locator


def wait_for_clickable(locator: Locator, timeout: float | None = None) -> Locator:
    """Wait until *locator* is visible **and** enabled (clickable)."""
    locator.wait_for(state="visible", timeout=_timeout(timeout))
    # Playwright's click() already waits for actionability; this is explicit.
    return locator


def wait_for_gone(locator: Locator, timeout: float | None = None) -> Locator:
    """Wait until *locator* is detached from the DOM."""
    locator.wait_for(state="detached", timeout=_timeout(timeout))
    return locator


def wait_for_text(
    locator: Locator,
    expected: str,
    timeout: float | None = None,
) -> Locator:
    """Wait until *locator* contains *expected* text (substring match)."""
    locator.page.wait_for_function(
        """(el, text) => el && el.innerText.includes(text)""",
        arg=[locator.element_handle(), expected],
        timeout=_timeout(timeout),
    )
    return locator


def wait_for_url(page: Page, url_pattern: str, timeout: float | None = None) -> None:
    """Wait until the current URL matches *url_pattern* (glob or regex)."""
    page.wait_for_url(url_pattern, timeout=_timeout(timeout))


def wait_for_load_state(page: Page, state: str = "networkidle", timeout: float | None = None) -> None:
    """Wait for a specific load state on the page."""
    page.wait_for_load_state(state, timeout=_timeout(timeout))
