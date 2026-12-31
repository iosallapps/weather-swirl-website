"""What every page shares: addresses, the one switch, and the colours of the app's own scales."""

# The one switch. False: "coming to the App Store", no store link anywhere, no banner.
# True: Apple's badge, the header button, the smart banner and the store link in the structured data.
LIVE = False

SITE = "https://weatherswirl.com"
APP_ID = "6853727371"
APP_STORE_URL = f"https://apps.apple.com/app/id{APP_ID}"
CONTACT = "iosallapps@gmail.com"
DEVELOPER = "Darius Cirjan"
UPDATED = {"en": "31 December 2026", "ro": "31 decembrie 2026"}
LASTMOD = "2026-12-31"
VERSION = "1"

LANGS = ("en", "ro")
PREFIX = {"en": "/", "ro": "/ro/"}
PAGES = {"home": "", "support": "support.html", "privacy": "privacy.html", "terms": "terms.html"}

# The grades of the National Hurricane Center with the least steady wind of each: sign, colour, light ink, mph, km/h.
GRADES = [
    ("TD", "#4E9BD8", False, 0, 0), ("TS", "#2FA38F", False, 39, 63), ("1", "#F4CF4B", False, 74, 119),
    ("2", "#F3A53A", False, 96, 154), ("3", "#EB7431", False, 111, 178), ("4", "#CF3A3A", True, 130, 209),
    ("5", "#9A2D8C", True, 157, 252),
]


def url(page, lang):
    return PREFIX[lang] + PAGES[page]
