# Crawlora Shop.app Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `16`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| shop_app | `shop_app.analysis` | `shop-app-analysis` | `GET /shop-app/analysis` | `query` (query String required)<br>`limit` (query i64)<br>`in_stock` (query bool)<br>`on_sale` (query bool)<br>`deep_search` (query bool) | `ApiKeyAuth` | `ShopAppAnalysisResponse` |  |
| shop_app | `shop_app.categories` | `shop-app-categories` | `GET /shop-app/categories` | none | `ApiKeyAuth` | `ShopAppCategoriesResponse` |  |
| shop_app | `shop_app.product` | `shop-app-product` | `GET /shop-app/products/{id}` | `id` (path String required)<br>`variant_id` (query String) | `ApiKeyAuth` | `ShopAppProductResponse` |  |
| shop_app | `shop_app.product_related` | `shop-app-product-related` | `GET /shop-app/products/{id}/related` | `id` (path String required)<br>`limit` (query i64) | `ApiKeyAuth` | `ShopAppProductRelatedResponse` |  |
| shop_app | `shop_app.product_reviews` | `shop-app-product-reviews` | `GET /shop-app/products/{id}/reviews` | `id` (path String required)<br>`limit` (query i64) | `ApiKeyAuth` | `ShopAppProductReviewsResponse` |  |
| shop_app | `shop_app.product_shop` | `shop-app-product-shop` | `GET /shop-app/products/{id}/shop` | `id` (path String required) | `ApiKeyAuth` | `ShopAppProductShopResponse` |  |
| shop_app | `shop_app.product_variant` | `shop-app-product-variant` | `GET /shop-app/products/{id}/variant` | `id` (path String required)<br>`selected_options` (query String) | `ApiKeyAuth` | `ShopAppProductVariantResponse` |  |
| shop_app | `shop_app.product_variants` | `shop-app-product-variants` | `GET /shop-app/products/{id}/variants` | `id` (path String required)<br>`selected_options` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `ShopAppProductVariantsResponse` |  |
| shop_app | `shop_app.search` | `shop-app-search` | `GET /shop-app/search` | `query` (query String required)<br>`limit` (query i64)<br>`in_stock` (query bool)<br>`on_sale` (query bool)<br>`deep_search` (query bool) | `ApiKeyAuth` | `ShopAppSearchResponse` |  |
| shop_app | `shop_app.shop` | `shop-app-shop` | `GET /shop-app/shops/{handle}` | `handle` (path String required) | `ApiKeyAuth` | `ShopAppShopResponse` |  |
| shop_app | `shop_app.collection_products` | `shop-app-collection-products` | `GET /shop-app/shops/{handle}/collections/{collection_id}/products` | `handle` (path String required)<br>`collection_id` (path String required)<br>`limit` (query i64)<br>`sort_by` (query String enum{MOST_SALES, PRICE_LOW_TO_HIGH, PRICE_HIGH_TO_LOW, RELEVANCE})<br>`in_stock` (query bool) | `ApiKeyAuth` | `ShopAppCollectionProductsResponse` |  |
| shop_app | `shop_app.shop_locations` | `shop-app-shop-locations` | `GET /shop-app/shops/{handle}/locations` | `handle` (path String required)<br>`limit` (query i64) | `ApiKeyAuth` | `ShopAppShopLocationsResponse` |  |
| shop_app | `shop_app.shop_products` | `shop-app-shop-products` | `GET /shop-app/shops/{handle}/products` | `handle` (path String required)<br>`limit` (query i64)<br>`sort_by` (query String enum{MOST_SALES, PRICE_LOW_TO_HIGH, PRICE_HIGH_TO_LOW, RELEVANCE})<br>`in_stock` (query bool) | `ApiKeyAuth` | `ShopAppShopProductsResponse` |  |
| shop_app | `shop_app.shop_reviews` | `shop-app-shop-reviews` | `GET /shop-app/shops/{handle}/reviews` | `handle` (path String required)<br>`limit` (query i64) | `ApiKeyAuth` | `ShopAppShopReviewsResponse` |  |
| shop_app | `shop_app.shop_typeahead` | `shop-app-shop-typeahead` | `GET /shop-app/shops/{handle}/typeahead` | `handle` (path String required)<br>`query` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `ShopAppShopTypeaheadResponse` |  |
| shop_app | `shop_app.suggestions` | `shop-app-suggestions` | `GET /shop-app/suggestions` | `query` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `ShopAppSuggestionsResponse` |  |
