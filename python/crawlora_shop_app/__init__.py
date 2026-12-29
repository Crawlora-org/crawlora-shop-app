"""Typed Shop.app client for the Crawlora hosted API."""

from .platform import ShopAppClient, AsyncShopAppClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ShopAppClient
AsyncClient = AsyncShopAppClient
__version__ = '0.2.0'
DISPLAY_NAME = 'Shop.app'
PLATFORM = 'shop-app'
CONTRACT_REVISION = 'sha256:2582bb7a6738c3660ae34486a9a249587cc8916194cafdc43b79fd793bc6aad1'

__all__ = [
    "ShopAppClient", "AsyncShopAppClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
