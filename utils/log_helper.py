"""
Structured logging helpers for UI tests.

Provides a pre-configured logger and a ``log_step`` context manager that
emits clear "STEP >> ..." / "<< STEP" markers in pytest output.
"""

from __future__ import annotations

import logging
from contextlib import contextmanager
from typing import Generator

# ── Logger setup ──────────────────────────────────────────────────────────────
_LOG_FORMAT = "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s"
logging.basicConfig(level=logging.INFO, format=_LOG_FORMAT, datefmt="%H:%M:%S")

logger = logging.getLogger("csghub_uitest")


@contextmanager
def log_step(name: str) -> Generator[None, None, None]:
    """
    Context manager that logs a named test step boundary.

    Usage::

        with log_step("Open dashboard"):
            dashboard_page.navigate()
            assert dashboard_page.is_loaded()
    """
    logger.info("STEP >> %s", name)
    try:
        yield
    except Exception:
        logger.error("STEP << %s [FAILED]", name)
        raise
    else:
        logger.info("STEP << %s [OK]", name)
