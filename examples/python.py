import os

from crawlora_shop_app import ShopAppClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ShopAppClient(api_key=api_key) as client:
    search = client.search(query='coffee grinder', limit=3)
    print('search', search)
    categories = client.categories()
    print('categories', categories)
