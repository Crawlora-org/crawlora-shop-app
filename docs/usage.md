# Shop.app API endpoint reference and client usage

This reference lists all 16 public Shop.app API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/shop-app`, `crawlora-shop-app`, and `crawlora-shop-app` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Shop.app locally; Crawlora is independent from and not endorsed by Shop.app or its owners.

The package tracks the public API contract revision `sha256:2582bb7a6738c3660ae34486a9a249587cc8916194cafdc43b79fd793bc6aad1` bundled with release `0.2.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `shop-app`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `analysis` | `analysis` | `shop_app.analysis` | `GET /shop-app/analysis` | `query` (query, required), `limit` (query, optional), `in_stock` (query, optional), `on_sale` (query, optional), `deep_search` (query, optional) | Analyze Shop.app query results |
| `categories` | `categories` | `shop_app.categories` | `GET /shop-app/categories` | — | List Shop.app categories |
| `collectionProducts` | `collection_products` | `shop_app.collection_products` | `GET /shop-app/shops/{handle}/collections/{collection_id}/products` | `handle` (path, required), `collection_id` (path, required), `limit` (query, optional), `sort_by` (query, optional; values: `MOST_SALES`, `PRICE_LOW_TO_HIGH`, `PRICE_HIGH_TO_LOW`, `RELEVANCE`), `in_stock` (query, optional) | List Shop.app collection products |
| `product` | `product` | `shop_app.product` | `GET /shop-app/products/{id}` | `id` (path, required), `variant_id` (query, optional) | Get Shop.app product |
| `productRelated` | `product_related` | `shop_app.product_related` | `GET /shop-app/products/{id}/related` | `id` (path, required), `limit` (query, optional) | List Shop.app related products |
| `productReviews` | `product_reviews` | `shop_app.product_reviews` | `GET /shop-app/products/{id}/reviews` | `id` (path, required), `limit` (query, optional) | List Shop.app product reviews |
| `productShop` | `product_shop` | `shop_app.product_shop` | `GET /shop-app/products/{id}/shop` | `id` (path, required) | Get the Shop.app shop for a product |
| `productVariant` | `product_variant` | `shop_app.product_variant` | `GET /shop-app/products/{id}/variant` | `id` (path, required), `selected_options` (query, optional) | Get a Shop.app product variant by selected options |
| `productVariants` | `product_variants` | `shop_app.product_variants` | `GET /shop-app/products/{id}/variants` | `id` (path, required), `selected_options` (query, optional), `limit` (query, optional) | List Shop.app product variants |
| `search` | `search` | `shop_app.search` | `GET /shop-app/search` | `query` (query, required), `limit` (query, optional), `in_stock` (query, optional), `on_sale` (query, optional), `deep_search` (query, optional) | Search Shop.app products |
| `shop` | `shop` | `shop_app.shop` | `GET /shop-app/shops/{handle}` | `handle` (path, required) | Get Shop.app shop |
| `shopLocations` | `shop_locations` | `shop_app.shop_locations` | `GET /shop-app/shops/{handle}/locations` | `handle` (path, required), `limit` (query, optional) | List Shop.app shop locations |
| `shopProducts` | `shop_products` | `shop_app.shop_products` | `GET /shop-app/shops/{handle}/products` | `handle` (path, required), `limit` (query, optional), `sort_by` (query, optional; values: `MOST_SALES`, `PRICE_LOW_TO_HIGH`, `PRICE_HIGH_TO_LOW`, `RELEVANCE`), `in_stock` (query, optional) | List Shop.app shop products |
| `shopReviews` | `shop_reviews` | `shop_app.shop_reviews` | `GET /shop-app/shops/{handle}/reviews` | `handle` (path, required), `limit` (query, optional) | List Shop.app shop reviews |
| `shopTypeahead` | `shop_typeahead` | `shop_app.shop_typeahead` | `GET /shop-app/shops/{handle}/typeahead` | `handle` (path, required), `query` (query, required), `limit` (query, optional) | Suggest products and collections inside a Shop.app shop |
| `suggestions` | `suggestions` | `shop_app.suggestions` | `GET /shop-app/suggestions` | `query` (query, required), `limit` (query, optional) | Suggest Shop.app searches |

## Client forms

- JavaScript: import `ShopAppClient` (also exported as `Client`) from `@crawlora-org/shop-app`; use `new ShopAppClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ShopAppClient` (also exported as `Client`) from `crawlora_shop_app`; use `with ShopAppClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncShopAppClient`, used with `async with` and `await`.
- Rust: add `crawlora-shop-app` with Cargo; import `Client` and the generated operation parameter struct, then call `client.shop-app.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-shop-app/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
