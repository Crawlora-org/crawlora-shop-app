# Crawlora Shop.app JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `16`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| shopApp | `shopApp.analysis` | `shop-app-analysis` | `GET /shop-app/analysis` | `query` (query string required)<br>`limit` (query number)<br>`in_stock` (query boolean)<br>`on_sale` (query boolean)<br>`deep_search` (query boolean) | `ApiKeyAuth` | `ShopAppAnalysisResponse` |  |
| shopApp | `shopApp.categories` | `shop-app-categories` | `GET /shop-app/categories` | none | `ApiKeyAuth` | `ShopAppCategoriesResponse` |  |
| shopApp | `shopApp.product` | `shop-app-product` | `GET /shop-app/products/{id}` | `id` (path string required)<br>`variant_id` (query string) | `ApiKeyAuth` | `ShopAppProductResponse` |  |
| shopApp | `shopApp.productRelated` | `shop-app-product-related` | `GET /shop-app/products/{id}/related` | `id` (path string required)<br>`limit` (query number) | `ApiKeyAuth` | `ShopAppProductRelatedResponse` |  |
| shopApp | `shopApp.productReviews` | `shop-app-product-reviews` | `GET /shop-app/products/{id}/reviews` | `id` (path string required)<br>`limit` (query number) | `ApiKeyAuth` | `ShopAppProductReviewsResponse` |  |
| shopApp | `shopApp.productShop` | `shop-app-product-shop` | `GET /shop-app/products/{id}/shop` | `id` (path string required) | `ApiKeyAuth` | `ShopAppProductShopResponse` |  |
| shopApp | `shopApp.productVariant` | `shop-app-product-variant` | `GET /shop-app/products/{id}/variant` | `id` (path string required)<br>`selected_options` (query string) | `ApiKeyAuth` | `ShopAppProductVariantResponse` |  |
| shopApp | `shopApp.productVariants` | `shop-app-product-variants` | `GET /shop-app/products/{id}/variants` | `id` (path string required)<br>`selected_options` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `ShopAppProductVariantsResponse` |  |
| shopApp | `shopApp.search` | `shop-app-search` | `GET /shop-app/search` | `query` (query string required)<br>`limit` (query number)<br>`in_stock` (query boolean)<br>`on_sale` (query boolean)<br>`deep_search` (query boolean) | `ApiKeyAuth` | `ShopAppSearchResponse` |  |
| shopApp | `shopApp.shop` | `shop-app-shop` | `GET /shop-app/shops/{handle}` | `handle` (path string required) | `ApiKeyAuth` | `ShopAppShopResponse` |  |
| shopApp | `shopApp.collectionProducts` | `shop-app-collection-products` | `GET /shop-app/shops/{handle}/collections/{collection_id}/products` | `handle` (path string required)<br>`collection_id` (path string required)<br>`limit` (query number)<br>`sort_by` (query "MOST_SALES" \| "PRICE_LOW_TO_HIGH" \| "PRICE_HIGH_TO_LOW" \| "RELEVANCE")<br>`in_stock` (query boolean) | `ApiKeyAuth` | `ShopAppCollectionProductsResponse` |  |
| shopApp | `shopApp.shopLocations` | `shop-app-shop-locations` | `GET /shop-app/shops/{handle}/locations` | `handle` (path string required)<br>`limit` (query number) | `ApiKeyAuth` | `ShopAppShopLocationsResponse` |  |
| shopApp | `shopApp.shopProducts` | `shop-app-shop-products` | `GET /shop-app/shops/{handle}/products` | `handle` (path string required)<br>`limit` (query number)<br>`sort_by` (query "MOST_SALES" \| "PRICE_LOW_TO_HIGH" \| "PRICE_HIGH_TO_LOW" \| "RELEVANCE")<br>`in_stock` (query boolean) | `ApiKeyAuth` | `ShopAppShopProductsResponse` |  |
| shopApp | `shopApp.shopReviews` | `shop-app-shop-reviews` | `GET /shop-app/shops/{handle}/reviews` | `handle` (path string required)<br>`limit` (query number) | `ApiKeyAuth` | `ShopAppShopReviewsResponse` |  |
| shopApp | `shopApp.shopTypeahead` | `shop-app-shop-typeahead` | `GET /shop-app/shops/{handle}/typeahead` | `handle` (path string required)<br>`query` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `ShopAppShopTypeaheadResponse` |  |
| shopApp | `shopApp.suggestions` | `shop-app-suggestions` | `GET /shop-app/suggestions` | `query` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `ShopAppSuggestionsResponse` |  |
