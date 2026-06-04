"""
Centralised constants for CSGHub Lite UI tests.

All route paths, navigation keys, and commonly used CSS selectors live here
so that UI changes only require updates in one place.
"""


# ── Route paths ────────────────────────────────────────────────────────────────
class Routes:
    """URL path constants matching the Preact router in web/src/app.tsx."""

    DASHBOARD = "/"
    MARKETPLACE = "/marketplace"
    LIBRARY = "/library"
    LIBRARY_MODEL_DETAIL = "/library/detail/{model}"  # use .format(model=...)
    DATASETS = "/datasets"
    CHAT = "/chat"
    IMAGES = "/images"
    AI_APPS = "/ai-apps"
    AI_APP_SHELL = "/ai-apps/shell"
    AI_GATEWAY = "/ai-gateway"
    SETTINGS = "/settings"
    PRICING = "/pricing"


# ── Navigation items (order matches the sidebar) ──────────────────────────────
NAV_ITEMS = [
    {"key": "dashboard", "path": Routes.DASHBOARD},
    {"key": "marketplace", "path": Routes.MARKETPLACE},
    {"key": "library", "path": Routes.LIBRARY},
    {"key": "datasets", "path": Routes.DATASETS},
    {"key": "chat", "path": Routes.CHAT},
    {"key": "images", "path": Routes.IMAGES},
    {"key": "aiApps", "path": Routes.AI_APPS},
    {"key": "aiGateway", "path": Routes.AI_GATEWAY},
]

# Bottom-of-sidebar links (outside the main nav list)
SIDEBAR_BOTTOM_LINKS = [
    {"key": "settings", "path": Routes.SETTINGS},
    {"key": "pricing", "path": Routes.PRICING},
]

# ── Tailwind / CSS selectors ──────────────────────────────────────────────────
class Selectors:
    """Commonly used CSS selectors derived from the Tailwind classes in the UI."""

    # Layout
    SIDEBAR = "aside"
    SIDEBAR_LOGO_IMG = "aside img[alt='CSGHub Lite']"
    SIDEBAR_LOGO_TEXT = "aside span"
    MAIN_CONTENT = "main"
    FOOTER = "main > div:last-child"

    # Navigation
    NAV_LINKS = "aside nav a"
    NAV_ACTIVE_LINK = "aside nav a.bg-indigo-50"
    SETTINGS_LINK = "aside a[href='/settings']"
    PRICING_LINK = "aside a[href='/pricing']"
    HELP_LINK = "aside a[href*='opencsg.com']"

    # Common component classes
    CARD_WHITE = "div.bg-white.rounded-xl"
    SECTION_HEADING = "h2"
    EMPTY_STATE_TEXT = "p.text-gray-400"

    # Buttons
    BTN_PRIMARY = "button.bg-indigo-600"
    BTN_DANGER = "button.border-red-300"
    BTN_OUTLINE = "button.border"

    # Form elements
    SEARCH_INPUT = "input[type='search'], input[placeholder*='earch']"
    TEXTAREA_INPUT = "textarea"


# ── i18n keys (English defaults, used for content assertions) ─────────────────
class I18nKeys:
    """
    Partial mapping of i18n keys to their expected English text.
    Used when asserting visible text on the page.
    """

    NAV_DASHBOARD = "Dashboard"
    NAV_MARKETPLACE = "Marketplace"
    NAV_LIBRARY = "Library"
    NAV_DATASETS = "Datasets"
    NAV_CHAT = "Chat"
    NAV_IMAGES = "Images"
    NAV_AI_APPS = "AI Apps"
    NAV_AI_GATEWAY = "AI Gateway"
    NAV_SETTINGS = "Settings"
    NAV_PRICING = "Pricing"
    NAV_HELP = "Help"

    FOOTER_TEXT = "OpenCSG"
