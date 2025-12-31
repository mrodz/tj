import logging
import os
from typing import Literal, Self, TypedDict

FORMAT = "%(levelname)s - %(message)s"
FORMATTER = logging.Formatter(FORMAT)
SRC_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE_PATH = os.path.join(SRC_DIR, '../output/cache.bin')
LOGGER = logging.getLogger("TJ Scraper")
SIZE = 631

LOGGER.propagate = False
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(FORMATTER)
LOGGER.addHandler(console_handler)

STATES_LIST_URL = "https://locations.traderjoes.com"
ADDRESS_QUERY = "https://nominatim.openstreetmap.org/search"

# https://schema.org/PostalAddress
PostalAddress = TypedDict(
    "PostalAddress",
    {
        "@context": Literal["https://schema.org"],
        "@type": Literal["PostalAddress"],
        "@id": str,
        "name": str,
        "streetAddress": str,
        "addressLocality": str,
        "addressRegion": str,
        "postalCode": str,
        "addressCountry": Literal["US"],
        "telephone": str,
    },
)