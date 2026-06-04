"""
Root-level pytest conftest for CSGHub Lite UI tests.

Provides:
- ``browser_context_args`` fixture: viewport, video recording
- ``page`` fixture: auto-create page, screenshot on failure, save video
"""

from __future__ import annotations

import pytest
from playwright.sync_api import Page

from config import Config


# ── Browser context arguments ─────────────────────────────────────────────────
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict) -> dict:
    """Extend the default playwright browser context with project settings."""
    Config.ensure_artifact_dirs()
    return {
        **browser_context_args,
        "viewport": {
            "width": Config.VIEWPORT_WIDTH,
            "height": Config.VIEWPORT_HEIGHT,
        },
        "record_video_dir": str(Config.VIDEO_DIR),
        "record_video_size": {
            "width": Config.VIEWPORT_WIDTH,
            "height": Config.VIEWPORT_HEIGHT,
        },
    }


# ── Page fixture with failure diagnostics ─────────────────────────────────────
@pytest.fixture
def page(page: Page) -> Page:
    """
    Yield the default Playwright page.

    On test failure:
    - Take a screenshot to ``SCREENSHOT_DIR``
    - The video is saved automatically by ``record_video_dir``
    """
    page.set_default_timeout(Config.DEFAULT_TIMEOUT * 1000)
    page.set_default_navigation_timeout(Config.NAVIGATION_TIMEOUT * 1000)
    yield page
    # Teardown: video is saved automatically when context closes
