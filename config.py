"""
Configuration management for CSGHub Lite UI tests.

All configurable values are read from environment variables with sensible defaults.
Usage:
    from config import Config
    config = Config()
    print(config.base_url)
"""

import os
from pathlib import Path


class Config:
    """Centralised test configuration loaded from environment variables."""

    # ── Server ──────────────────────────────────────────────────────────
    BASE_URL: str = os.getenv("CSGHUB_BASE_URL", "http://localhost:11435")

    # ── Timeouts (seconds) ──────────────────────────────────────────────
    DEFAULT_TIMEOUT: int = int(os.getenv("CSGHUB_TIMEOUT", "10"))
    NAVIGATION_TIMEOUT: int = int(os.getenv("CSGHUB_NAV_TIMEOUT", "30"))

    # ── Browser ─────────────────────────────────────────────────────────
    SLOW_MO: int = int(os.getenv("CSGHUB_SLOW_MO", "0"))
    VIEWPORT_WIDTH: int = int(os.getenv("CSGHUB_VIEWPORT_W", "1280"))
    VIEWPORT_HEIGHT: int = int(os.getenv("CSGHUB_VIEWPORT_H", "800"))
    HEADLESS: bool = os.getenv("CSGHUB_HEADLESS", "true").lower() in ("1", "true", "yes")

    # ── Artifacts ────────────────────────────────────────────────────────
    _PROJECT_ROOT: Path = Path(__file__).resolve().parent
    VIDEO_DIR: Path = _PROJECT_ROOT / os.getenv("CSGHUB_VIDEO_DIR", "artifacts/videos")
    SCREENSHOT_DIR: Path = _PROJECT_ROOT / os.getenv("CSGHUB_SCREENSHOT_DIR", "artifacts/screenshots")
    TRACE_DIR: Path = _PROJECT_ROOT / os.getenv("CSGHUB_TRACE_DIR", "artifacts/traces")

    @classmethod
    def ensure_artifact_dirs(cls) -> None:
        """Create artifact directories if they don't exist."""
        for d in (cls.VIDEO_DIR, cls.SCREENSHOT_DIR, cls.TRACE_DIR):
            d.mkdir(parents=True, exist_ok=True)


# Singleton instance for convenience
config = Config()
