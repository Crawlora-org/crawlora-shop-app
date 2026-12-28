"""Typed Shop.app client for the Crawlora hosted API."""

from .platform import ShopAppClient, AsyncShopAppClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ShopAppClient
AsyncClient = AsyncShopAppClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Shop.app'
PLATFORM = 'shop-app'
CONTRACT_REVISION = '6173d79ccc431ffcfb76db944da2003093bd9899'

__all__ = [
    "ShopAppClient", "AsyncShopAppClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
