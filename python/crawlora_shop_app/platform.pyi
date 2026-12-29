from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelShopappSuggestionsResponseDoc = TypedDict('ModelShopappSuggestionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappSuggestResponse = TypedDict('ModelShopappSuggestResponse', {
    'limit': NotRequired[int],
    'query': NotRequired[str],
    'suggestions': NotRequired[list[ModelShopappSuggestionItem]],
}, total=False)

ModelShopappSuggestionItem = TypedDict('ModelShopappSuggestionItem', {
    'image': NotRequired[str],
    'rating': NotRequired[float],
    'shop_handle': NotRequired[str],
    'shop_id': NotRequired[str],
    'shop_name': NotRequired[str],
    'text': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopappShopTypeaheadResponseDoc = TypedDict('ModelShopappShopTypeaheadResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappShopTypeaheadResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappShopTypeaheadResponse = TypedDict('ModelShopappShopTypeaheadResponse', {
    'limit': NotRequired[int],
    'query': NotRequired[str],
    'shop_handle': NotRequired[str],
    'shop_id': NotRequired[str],
    'suggestions': NotRequired[list[ModelShopappShopTypeaheadItem]],
}, total=False)

ModelShopappShopTypeaheadItem = TypedDict('ModelShopappShopTypeaheadItem', {
    'collection': NotRequired[ModelShopappShopCollection],
    'id': NotRequired[str],
    'position': NotRequired[int],
    'product': NotRequired[ModelShopappProductItem],
    'text': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopappProductItem = TypedDict('ModelShopappProductItem', {
    'currency': NotRequired[str],
    'group_query': NotRequired[str],
    'group_title': NotRequired[str],
    'id': NotRequired[str],
    'image': NotRequired[str],
    'image_alt': NotRequired[str],
    'on_sale': NotRequired[bool],
    'original_price': NotRequired[float],
    'position': NotRequired[int],
    'price': NotRequired[float],
    'shop_id': NotRequired[str],
    'shop_name': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'variant_id': NotRequired[str],
}, total=False)

ModelShopappShopCollection = TypedDict('ModelShopappShopCollection', {
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopappShopReviewsResponseDoc = TypedDict('ModelShopappShopReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappShopReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappShopReviewsResponse = TypedDict('ModelShopappShopReviewsResponse', {
    'limit': NotRequired[int],
    'next_cursor': NotRequired[str],
    'reviews': NotRequired[list[ModelShopappReviewItem]],
    'shop_handle': NotRequired[str],
    'shop_id': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelShopappReviewItem = TypedDict('ModelShopappReviewItem', {
    'author': NotRequired[str],
    'body': NotRequired[str],
    'date': NotRequired[str],
    'helpful_count': NotRequired[int],
    'id': NotRequired[str],
    'product': NotRequired[ModelShopappReviewProduct],
    'rating': NotRequired[float],
    'title': NotRequired[str],
    'variant_label': NotRequired[str],
}, total=False)

ModelShopappReviewProduct = TypedDict('ModelShopappReviewProduct', {
    'id': NotRequired[str],
    'image': NotRequired[str],
    'image_alt': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'variant': NotRequired[str],
}, total=False)

ModelShopappShopProductsResponseDoc = TypedDict('ModelShopappShopProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappShopProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappShopProductsResponse = TypedDict('ModelShopappShopProductsResponse', {
    'collection': NotRequired[ModelShopappShopCollection],
    'collection_id': NotRequired[str],
    'limit': NotRequired[int],
    'next_cursor': NotRequired[str],
    'products': NotRequired[list[ModelShopappProductItem]],
    'shop_handle': NotRequired[str],
    'sort_by': NotRequired[str],
}, total=False)

ModelShopappShopLocationsResponseDoc = TypedDict('ModelShopappShopLocationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappShopLocationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappShopLocationsResponse = TypedDict('ModelShopappShopLocationsResponse', {
    'limit': NotRequired[int],
    'locations': NotRequired[list[ModelShopappShopLocationItem]],
    'next_cursor': NotRequired[str],
    'shop_handle': NotRequired[str],
    'shop_id': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelShopappShopLocationItem = TypedDict('ModelShopappShopLocationItem', {
    'address': NotRequired[ModelShopappLocationAddress],
    'id': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
}, total=False)

ModelShopappLocationAddress = TypedDict('ModelShopappLocationAddress', {
    'address1': NotRequired[str],
    'address2': NotRequired[str],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'postal_code': NotRequired[str],
    'zone_code': NotRequired[str],
}, total=False)

ModelShopappShopResponseDoc = TypedDict('ModelShopappShopResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappShopResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappShopResponse = TypedDict('ModelShopappShopResponse', {
    'shop': NotRequired[ModelShopappShopDetail],
}, total=False)

ModelShopappShopDetail = TypedDict('ModelShopappShopDetail', {
    'banner': NotRequired[str],
    'collections': NotRequired[list[ModelShopappShopCollection]],
    'description': NotRequired[str],
    'handle': NotRequired[str],
    'id': NotRequired[str],
    'logo': NotRequired[str],
    'name': NotRequired[str],
    'rating': NotRequired[float],
    'reviews_count': NotRequired[int],
    'shopify_id': NotRequired[str],
    'storefront': NotRequired[str],
    'url': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

ModelShopappSearchResponseDoc = TypedDict('ModelShopappSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappSearchResponse = TypedDict('ModelShopappSearchResponse', {
    'groups': NotRequired[list[ModelShopappSearchGroup]],
    'limit': NotRequired[int],
    'products': NotRequired[list[ModelShopappProductItem]],
    'query': NotRequired[str],
}, total=False)

ModelShopappSearchGroup = TypedDict('ModelShopappSearchGroup', {
    'product_ids': NotRequired[list[str]],
    'products_seen': NotRequired[int],
    'query': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelShopappVariantsResponseDoc = TypedDict('ModelShopappVariantsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappVariantsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappVariantsResponse = TypedDict('ModelShopappVariantsResponse', {
    'limit': NotRequired[int],
    'product_id': NotRequired[str],
    'variants': NotRequired[list[ModelShopappVariantItem]],
}, total=False)

ModelShopappVariantItem = TypedDict('ModelShopappVariantItem', {
    'available_for_sale': NotRequired[bool],
    'currency': NotRequired[str],
    'gid': NotRequired[str],
    'id': NotRequired[str],
    'image': NotRequired[ModelShopappImageItem],
    'options': NotRequired[dict[str, str]],
    'original_price': NotRequired[float],
    'price': NotRequired[float],
    'requires_shipping': NotRequired[bool],
    'title': NotRequired[str],
}, total=False)

ModelShopappImageItem = TypedDict('ModelShopappImageItem', {
    'alt': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopappProductVariantResponseDoc = TypedDict('ModelShopappProductVariantResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappProductVariantResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappProductVariantResponse = TypedDict('ModelShopappProductVariantResponse', {
    'product_id': NotRequired[str],
    'variant': NotRequired[ModelShopappVariantItem],
}, total=False)

ModelShopappProductShopResponseDoc = TypedDict('ModelShopappProductShopResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappProductShopResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappProductShopResponse = TypedDict('ModelShopappProductShopResponse', {
    'product_id': NotRequired[str],
    'shop': NotRequired[ModelShopappShopDetail],
}, total=False)

ModelShopappReviewsResponseDoc = TypedDict('ModelShopappReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappReviewsResponse = TypedDict('ModelShopappReviewsResponse', {
    'limit': NotRequired[int],
    'product_id': NotRequired[str],
    'reviews': NotRequired[list[ModelShopappReviewItem]],
}, total=False)

ModelShopappRelatedResponseDoc = TypedDict('ModelShopappRelatedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappRelatedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappRelatedResponse = TypedDict('ModelShopappRelatedResponse', {
    'limit': NotRequired[int],
    'product_id': NotRequired[str],
    'products': NotRequired[list[ModelShopappProductItem]],
}, total=False)

ModelShopappProductResponseDoc = TypedDict('ModelShopappProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappProductDetailResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappProductDetailResponse = TypedDict('ModelShopappProductDetailResponse', {
    'product': NotRequired[ModelShopappProductDetail],
}, total=False)

ModelShopappProductDetail = TypedDict('ModelShopappProductDetail', {
    'available': NotRequired[bool],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'external_url': NotRequired[str],
    'id': NotRequired[str],
    'images': NotRequired[list[ModelShopappImageItem]],
    'option_groups': NotRequired[list[ModelShopappOptionGroup]],
    'original_price': NotRequired[float],
    'price': NotRequired[float],
    'rating': NotRequired[float],
    'related_products': NotRequired[list[ModelShopappProductItem]],
    'reviews': NotRequired[list[ModelShopappReviewItem]],
    'reviews_count': NotRequired[int],
    'shop_handle': NotRequired[str],
    'shop_id': NotRequired[str],
    'shop_name': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'variant_id': NotRequired[str],
}, total=False)

ModelShopappOptionGroup = TypedDict('ModelShopappOptionGroup', {
    'name': NotRequired[str],
    'values': NotRequired[list[str]],
}, total=False)

ModelShopappCategoriesResponseDoc = TypedDict('ModelShopappCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappCategoriesResponse = TypedDict('ModelShopappCategoriesResponse', {
    'categories': NotRequired[list[ModelShopappCategoryItem]],
}, total=False)

ModelShopappCategoryItem = TypedDict('ModelShopappCategoryItem', {
    'children': NotRequired[list[ModelShopappCategoryItem]],
    'gid': NotRequired[str],
    'has_children': NotRequired[bool],
    'id': NotRequired[str],
    'image': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[list[ModelShopappCategoryPath]],
    'slug': NotRequired[str],
}, total=False)

ModelShopappCategoryPath = TypedDict('ModelShopappCategoryPath', {
    'gid': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelShopappAnalysisResponseDoc = TypedDict('ModelShopappAnalysisResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopappAnalysisResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopappAnalysisResponse = TypedDict('ModelShopappAnalysisResponse', {
    'currencies': NotRequired[list[str]],
    'discounts': NotRequired[ModelShopappDiscountSummary],
    'groups_count': NotRequired[int],
    'prices_by_currency': NotRequired[list[ModelShopappCurrencyPriceSummary]],
    'products_count': NotRequired[int],
    'query': NotRequired[str],
    'sale_count': NotRequired[int],
    'sampled_product_ids': NotRequired[list[str]],
    'shops_count': NotRequired[int],
    'top_shops': NotRequired[list[ModelShopappShopSummary]],
}, total=False)

ModelShopappShopSummary = TypedDict('ModelShopappShopSummary', {
    'count': NotRequired[int],
    'shop_id': NotRequired[str],
    'shop_name': NotRequired[str],
}, total=False)

ModelShopappCurrencyPriceSummary = TypedDict('ModelShopappCurrencyPriceSummary', {
    'average': NotRequired[float],
    'count': NotRequired[int],
    'currency': NotRequired[str],
    'max': NotRequired[float],
    'min': NotRequired[float],
}, total=False)

ModelShopappDiscountSummary = TypedDict('ModelShopappDiscountSummary', {
    'average_percent': NotRequired[float],
    'max_percent': NotRequired[float],
    'min_percent': NotRequired[float],
}, total=False)

ShopAppAnalysisResponse = ModelShopappAnalysisResponseDoc
ShopAppAnalysisParams = TypedDict('ShopAppAnalysisParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'limit': NotRequired[int],
    'in_stock': NotRequired[bool],
    'on_sale': NotRequired[bool],
    'deep_search': NotRequired[bool],
}, total=False)

ShopAppCategoriesResponse = ModelShopappCategoriesResponseDoc
ShopAppCategoriesParams = TypedDict('ShopAppCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

ShopAppProductResponse = ModelShopappProductResponseDoc
ShopAppProductParams = TypedDict('ShopAppProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'variant_id': NotRequired[str],
}, total=False)

ShopAppProductRelatedResponse = ModelShopappRelatedResponseDoc
ShopAppProductRelatedParams = TypedDict('ShopAppProductRelatedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppProductReviewsResponse = ModelShopappReviewsResponseDoc
ShopAppProductReviewsParams = TypedDict('ShopAppProductReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppProductShopResponse = ModelShopappProductShopResponseDoc
ShopAppProductShopParams = TypedDict('ShopAppProductShopParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

ShopAppProductVariantResponse = ModelShopappProductVariantResponseDoc
ShopAppProductVariantParams = TypedDict('ShopAppProductVariantParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'selected_options': NotRequired[str],
}, total=False)

ShopAppProductVariantsResponse = ModelShopappVariantsResponseDoc
ShopAppProductVariantsParams = TypedDict('ShopAppProductVariantsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'selected_options': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppSearchResponse = ModelShopappSearchResponseDoc
ShopAppSearchParams = TypedDict('ShopAppSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'limit': NotRequired[int],
    'in_stock': NotRequired[bool],
    'on_sale': NotRequired[bool],
    'deep_search': NotRequired[bool],
}, total=False)

ShopAppShopResponse = ModelShopappShopResponseDoc
ShopAppShopParams = TypedDict('ShopAppShopParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
}, total=False)

ShopAppCollectionProductsResponse = ModelShopappShopProductsResponseDoc
ShopAppCollectionProductsParams = TypedDict('ShopAppCollectionProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
    'collection_id': Required[str],
    'limit': NotRequired[int],
    'sort_by': NotRequired[Literal['MOST_SALES', 'PRICE_LOW_TO_HIGH', 'PRICE_HIGH_TO_LOW', 'RELEVANCE']],
    'in_stock': NotRequired[bool],
}, total=False)

ShopAppShopLocationsResponse = ModelShopappShopLocationsResponseDoc
ShopAppShopLocationsParams = TypedDict('ShopAppShopLocationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppShopProductsResponse = ModelShopappShopProductsResponseDoc
ShopAppShopProductsParams = TypedDict('ShopAppShopProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
    'limit': NotRequired[int],
    'sort_by': NotRequired[Literal['MOST_SALES', 'PRICE_LOW_TO_HIGH', 'PRICE_HIGH_TO_LOW', 'RELEVANCE']],
    'in_stock': NotRequired[bool],
}, total=False)

ShopAppShopReviewsResponse = ModelShopappShopReviewsResponseDoc
ShopAppShopReviewsParams = TypedDict('ShopAppShopReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppShopTypeaheadResponse = ModelShopappShopTypeaheadResponseDoc
ShopAppShopTypeaheadParams = TypedDict('ShopAppShopTypeaheadParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppSuggestionsResponse = ModelShopappSuggestionsResponseDoc
ShopAppSuggestionsParams = TypedDict('ShopAppSuggestionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

class ShopAppGroup:
    @overload
    def analysis(self, **params: Unpack[ShopAppAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    def analysis(self, **params: Unpack[ShopAppAnalysisTextResponseParams]) -> str: ...
    @overload
    def analysis(self, **params: Unpack[ShopAppAnalysisDefaultParams]) -> ShopAppAnalysisResponse: ...
    @overload
    def categories(self, **params: Unpack[ShopAppCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ShopAppCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ShopAppCategoriesDefaultParams]) -> ShopAppCategoriesResponse: ...
    @overload
    def product(self, **params: Unpack[ShopAppProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[ShopAppProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[ShopAppProductDefaultParams]) -> ShopAppProductResponse: ...
    @overload
    def product_related(self, **params: Unpack[ShopAppProductRelatedStreamParams]) -> BinaryIO: ...
    @overload
    def product_related(self, **params: Unpack[ShopAppProductRelatedTextResponseParams]) -> str: ...
    @overload
    def product_related(self, **params: Unpack[ShopAppProductRelatedDefaultParams]) -> ShopAppProductRelatedResponse: ...
    @overload
    def product_reviews(self, **params: Unpack[ShopAppProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def product_reviews(self, **params: Unpack[ShopAppProductReviewsTextResponseParams]) -> str: ...
    @overload
    def product_reviews(self, **params: Unpack[ShopAppProductReviewsDefaultParams]) -> ShopAppProductReviewsResponse: ...
    @overload
    def product_shop(self, **params: Unpack[ShopAppProductShopStreamParams]) -> BinaryIO: ...
    @overload
    def product_shop(self, **params: Unpack[ShopAppProductShopTextResponseParams]) -> str: ...
    @overload
    def product_shop(self, **params: Unpack[ShopAppProductShopDefaultParams]) -> ShopAppProductShopResponse: ...
    @overload
    def product_variant(self, **params: Unpack[ShopAppProductVariantStreamParams]) -> BinaryIO: ...
    @overload
    def product_variant(self, **params: Unpack[ShopAppProductVariantTextResponseParams]) -> str: ...
    @overload
    def product_variant(self, **params: Unpack[ShopAppProductVariantDefaultParams]) -> ShopAppProductVariantResponse: ...
    @overload
    def product_variants(self, **params: Unpack[ShopAppProductVariantsStreamParams]) -> BinaryIO: ...
    @overload
    def product_variants(self, **params: Unpack[ShopAppProductVariantsTextResponseParams]) -> str: ...
    @overload
    def product_variants(self, **params: Unpack[ShopAppProductVariantsDefaultParams]) -> ShopAppProductVariantsResponse: ...
    @overload
    def search(self, **params: Unpack[ShopAppSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ShopAppSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ShopAppSearchDefaultParams]) -> ShopAppSearchResponse: ...
    @overload
    def shop(self, **params: Unpack[ShopAppShopStreamParams]) -> BinaryIO: ...
    @overload
    def shop(self, **params: Unpack[ShopAppShopTextResponseParams]) -> str: ...
    @overload
    def shop(self, **params: Unpack[ShopAppShopDefaultParams]) -> ShopAppShopResponse: ...
    @overload
    def collection_products(self, **params: Unpack[ShopAppCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_products(self, **params: Unpack[ShopAppCollectionProductsTextResponseParams]) -> str: ...
    @overload
    def collection_products(self, **params: Unpack[ShopAppCollectionProductsDefaultParams]) -> ShopAppCollectionProductsResponse: ...
    @overload
    def shop_locations(self, **params: Unpack[ShopAppShopLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_locations(self, **params: Unpack[ShopAppShopLocationsTextResponseParams]) -> str: ...
    @overload
    def shop_locations(self, **params: Unpack[ShopAppShopLocationsDefaultParams]) -> ShopAppShopLocationsResponse: ...
    @overload
    def shop_products(self, **params: Unpack[ShopAppShopProductsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_products(self, **params: Unpack[ShopAppShopProductsTextResponseParams]) -> str: ...
    @overload
    def shop_products(self, **params: Unpack[ShopAppShopProductsDefaultParams]) -> ShopAppShopProductsResponse: ...
    @overload
    def shop_reviews(self, **params: Unpack[ShopAppShopReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_reviews(self, **params: Unpack[ShopAppShopReviewsTextResponseParams]) -> str: ...
    @overload
    def shop_reviews(self, **params: Unpack[ShopAppShopReviewsDefaultParams]) -> ShopAppShopReviewsResponse: ...
    @overload
    def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadStreamParams]) -> BinaryIO: ...
    @overload
    def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadTextResponseParams]) -> str: ...
    @overload
    def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadDefaultParams]) -> ShopAppShopTypeaheadResponse: ...
    @overload
    def suggestions(self, **params: Unpack[ShopAppSuggestionsStreamParams]) -> BinaryIO: ...
    @overload
    def suggestions(self, **params: Unpack[ShopAppSuggestionsTextResponseParams]) -> str: ...
    @overload
    def suggestions(self, **params: Unpack[ShopAppSuggestionsDefaultParams]) -> ShopAppSuggestionsResponse: ...

OperationId = Literal[
    'shop-app-analysis',
    'shop-app-categories',
    'shop-app-product',
    'shop-app-product-related',
    'shop-app-product-reviews',
    'shop-app-product-shop',
    'shop-app-product-variant',
    'shop-app-product-variants',
    'shop-app-search',
    'shop-app-shop',
    'shop-app-collection-products',
    'shop-app-shop-locations',
    'shop-app-shop-products',
    'shop-app-shop-reviews',
    'shop-app-shop-typeahead',
    'shop-app-suggestions',
]

class CrawloraClient:
    shop_app: ShopAppGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-analysis'],
        params: ShopAppAnalysisParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppAnalysisResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-categories'],
        params: ShopAppCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-product'],
        params: ShopAppProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-product-related'],
        params: ShopAppProductRelatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductRelatedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-product-reviews'],
        params: ShopAppProductReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-product-shop'],
        params: ShopAppProductShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductShopResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-product-variant'],
        params: ShopAppProductVariantParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductVariantResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-product-variants'],
        params: ShopAppProductVariantsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductVariantsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-search'],
        params: ShopAppSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-shop'],
        params: ShopAppShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppShopResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-collection-products'],
        params: ShopAppCollectionProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppCollectionProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-shop-locations'],
        params: ShopAppShopLocationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppShopLocationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-shop-products'],
        params: ShopAppShopProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppShopProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-shop-reviews'],
        params: ShopAppShopReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppShopReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-shop-typeahead'],
        params: ShopAppShopTypeaheadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppShopTypeaheadResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shop-app-suggestions'],
        params: ShopAppSuggestionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppSuggestionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-analysis'],
        params: ShopAppAnalysisParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppAnalysisResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-categories'],
        params: ShopAppCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-product'],
        params: ShopAppProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-product-related'],
        params: ShopAppProductRelatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductRelatedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-product-reviews'],
        params: ShopAppProductReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-product-shop'],
        params: ShopAppProductShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductShopResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-product-variant'],
        params: ShopAppProductVariantParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductVariantResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-product-variants'],
        params: ShopAppProductVariantsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppProductVariantsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-search'],
        params: ShopAppSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-shop'],
        params: ShopAppShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppShopResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-collection-products'],
        params: ShopAppCollectionProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppCollectionProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-shop-locations'],
        params: ShopAppShopLocationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppShopLocationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-shop-products'],
        params: ShopAppShopProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppShopProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-shop-reviews'],
        params: ShopAppShopReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppShopReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-shop-typeahead'],
        params: ShopAppShopTypeaheadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppShopTypeaheadResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shop-app-suggestions'],
        params: ShopAppSuggestionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ShopAppSuggestionsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ShopAppClient(CrawloraClient):
    def __enter__(self) -> ShopAppClient: ...
    @overload
    def analysis(self, **params: Unpack[ShopAppAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    def analysis(self, **params: Unpack[ShopAppAnalysisTextResponseParams]) -> str: ...
    @overload
    def analysis(self, **params: Unpack[ShopAppAnalysisDefaultParams]) -> ShopAppAnalysisResponse: ...
    @overload
    def categories(self, **params: Unpack[ShopAppCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ShopAppCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ShopAppCategoriesDefaultParams]) -> ShopAppCategoriesResponse: ...
    @overload
    def product(self, **params: Unpack[ShopAppProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[ShopAppProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[ShopAppProductDefaultParams]) -> ShopAppProductResponse: ...
    @overload
    def product_related(self, **params: Unpack[ShopAppProductRelatedStreamParams]) -> BinaryIO: ...
    @overload
    def product_related(self, **params: Unpack[ShopAppProductRelatedTextResponseParams]) -> str: ...
    @overload
    def product_related(self, **params: Unpack[ShopAppProductRelatedDefaultParams]) -> ShopAppProductRelatedResponse: ...
    @overload
    def product_reviews(self, **params: Unpack[ShopAppProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def product_reviews(self, **params: Unpack[ShopAppProductReviewsTextResponseParams]) -> str: ...
    @overload
    def product_reviews(self, **params: Unpack[ShopAppProductReviewsDefaultParams]) -> ShopAppProductReviewsResponse: ...
    @overload
    def product_shop(self, **params: Unpack[ShopAppProductShopStreamParams]) -> BinaryIO: ...
    @overload
    def product_shop(self, **params: Unpack[ShopAppProductShopTextResponseParams]) -> str: ...
    @overload
    def product_shop(self, **params: Unpack[ShopAppProductShopDefaultParams]) -> ShopAppProductShopResponse: ...
    @overload
    def product_variant(self, **params: Unpack[ShopAppProductVariantStreamParams]) -> BinaryIO: ...
    @overload
    def product_variant(self, **params: Unpack[ShopAppProductVariantTextResponseParams]) -> str: ...
    @overload
    def product_variant(self, **params: Unpack[ShopAppProductVariantDefaultParams]) -> ShopAppProductVariantResponse: ...
    @overload
    def product_variants(self, **params: Unpack[ShopAppProductVariantsStreamParams]) -> BinaryIO: ...
    @overload
    def product_variants(self, **params: Unpack[ShopAppProductVariantsTextResponseParams]) -> str: ...
    @overload
    def product_variants(self, **params: Unpack[ShopAppProductVariantsDefaultParams]) -> ShopAppProductVariantsResponse: ...
    @overload
    def search(self, **params: Unpack[ShopAppSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ShopAppSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ShopAppSearchDefaultParams]) -> ShopAppSearchResponse: ...
    @overload
    def shop(self, **params: Unpack[ShopAppShopStreamParams]) -> BinaryIO: ...
    @overload
    def shop(self, **params: Unpack[ShopAppShopTextResponseParams]) -> str: ...
    @overload
    def shop(self, **params: Unpack[ShopAppShopDefaultParams]) -> ShopAppShopResponse: ...
    @overload
    def collection_products(self, **params: Unpack[ShopAppCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_products(self, **params: Unpack[ShopAppCollectionProductsTextResponseParams]) -> str: ...
    @overload
    def collection_products(self, **params: Unpack[ShopAppCollectionProductsDefaultParams]) -> ShopAppCollectionProductsResponse: ...
    @overload
    def shop_locations(self, **params: Unpack[ShopAppShopLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_locations(self, **params: Unpack[ShopAppShopLocationsTextResponseParams]) -> str: ...
    @overload
    def shop_locations(self, **params: Unpack[ShopAppShopLocationsDefaultParams]) -> ShopAppShopLocationsResponse: ...
    @overload
    def shop_products(self, **params: Unpack[ShopAppShopProductsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_products(self, **params: Unpack[ShopAppShopProductsTextResponseParams]) -> str: ...
    @overload
    def shop_products(self, **params: Unpack[ShopAppShopProductsDefaultParams]) -> ShopAppShopProductsResponse: ...
    @overload
    def shop_reviews(self, **params: Unpack[ShopAppShopReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_reviews(self, **params: Unpack[ShopAppShopReviewsTextResponseParams]) -> str: ...
    @overload
    def shop_reviews(self, **params: Unpack[ShopAppShopReviewsDefaultParams]) -> ShopAppShopReviewsResponse: ...
    @overload
    def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadStreamParams]) -> BinaryIO: ...
    @overload
    def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadTextResponseParams]) -> str: ...
    @overload
    def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadDefaultParams]) -> ShopAppShopTypeaheadResponse: ...
    @overload
    def suggestions(self, **params: Unpack[ShopAppSuggestionsStreamParams]) -> BinaryIO: ...
    @overload
    def suggestions(self, **params: Unpack[ShopAppSuggestionsTextResponseParams]) -> str: ...
    @overload
    def suggestions(self, **params: Unpack[ShopAppSuggestionsDefaultParams]) -> ShopAppSuggestionsResponse: ...

class AsyncShopAppClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncShopAppClient: ...
    shop_app: _AsyncShopAppGroup
    @overload
    async def analysis(self, **params: Unpack[ShopAppAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    async def analysis(self, **params: Unpack[ShopAppAnalysisTextResponseParams]) -> str: ...
    @overload
    async def analysis(self, **params: Unpack[ShopAppAnalysisDefaultParams]) -> ShopAppAnalysisResponse: ...
    @overload
    async def categories(self, **params: Unpack[ShopAppCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ShopAppCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ShopAppCategoriesDefaultParams]) -> ShopAppCategoriesResponse: ...
    @overload
    async def product(self, **params: Unpack[ShopAppProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[ShopAppProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[ShopAppProductDefaultParams]) -> ShopAppProductResponse: ...
    @overload
    async def product_related(self, **params: Unpack[ShopAppProductRelatedStreamParams]) -> BinaryIO: ...
    @overload
    async def product_related(self, **params: Unpack[ShopAppProductRelatedTextResponseParams]) -> str: ...
    @overload
    async def product_related(self, **params: Unpack[ShopAppProductRelatedDefaultParams]) -> ShopAppProductRelatedResponse: ...
    @overload
    async def product_reviews(self, **params: Unpack[ShopAppProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_reviews(self, **params: Unpack[ShopAppProductReviewsTextResponseParams]) -> str: ...
    @overload
    async def product_reviews(self, **params: Unpack[ShopAppProductReviewsDefaultParams]) -> ShopAppProductReviewsResponse: ...
    @overload
    async def product_shop(self, **params: Unpack[ShopAppProductShopStreamParams]) -> BinaryIO: ...
    @overload
    async def product_shop(self, **params: Unpack[ShopAppProductShopTextResponseParams]) -> str: ...
    @overload
    async def product_shop(self, **params: Unpack[ShopAppProductShopDefaultParams]) -> ShopAppProductShopResponse: ...
    @overload
    async def product_variant(self, **params: Unpack[ShopAppProductVariantStreamParams]) -> BinaryIO: ...
    @overload
    async def product_variant(self, **params: Unpack[ShopAppProductVariantTextResponseParams]) -> str: ...
    @overload
    async def product_variant(self, **params: Unpack[ShopAppProductVariantDefaultParams]) -> ShopAppProductVariantResponse: ...
    @overload
    async def product_variants(self, **params: Unpack[ShopAppProductVariantsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_variants(self, **params: Unpack[ShopAppProductVariantsTextResponseParams]) -> str: ...
    @overload
    async def product_variants(self, **params: Unpack[ShopAppProductVariantsDefaultParams]) -> ShopAppProductVariantsResponse: ...
    @overload
    async def search(self, **params: Unpack[ShopAppSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ShopAppSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ShopAppSearchDefaultParams]) -> ShopAppSearchResponse: ...
    @overload
    async def shop(self, **params: Unpack[ShopAppShopStreamParams]) -> BinaryIO: ...
    @overload
    async def shop(self, **params: Unpack[ShopAppShopTextResponseParams]) -> str: ...
    @overload
    async def shop(self, **params: Unpack[ShopAppShopDefaultParams]) -> ShopAppShopResponse: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopAppCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopAppCollectionProductsTextResponseParams]) -> str: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopAppCollectionProductsDefaultParams]) -> ShopAppCollectionProductsResponse: ...
    @overload
    async def shop_locations(self, **params: Unpack[ShopAppShopLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_locations(self, **params: Unpack[ShopAppShopLocationsTextResponseParams]) -> str: ...
    @overload
    async def shop_locations(self, **params: Unpack[ShopAppShopLocationsDefaultParams]) -> ShopAppShopLocationsResponse: ...
    @overload
    async def shop_products(self, **params: Unpack[ShopAppShopProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_products(self, **params: Unpack[ShopAppShopProductsTextResponseParams]) -> str: ...
    @overload
    async def shop_products(self, **params: Unpack[ShopAppShopProductsDefaultParams]) -> ShopAppShopProductsResponse: ...
    @overload
    async def shop_reviews(self, **params: Unpack[ShopAppShopReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_reviews(self, **params: Unpack[ShopAppShopReviewsTextResponseParams]) -> str: ...
    @overload
    async def shop_reviews(self, **params: Unpack[ShopAppShopReviewsDefaultParams]) -> ShopAppShopReviewsResponse: ...
    @overload
    async def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadTextResponseParams]) -> str: ...
    @overload
    async def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadDefaultParams]) -> ShopAppShopTypeaheadResponse: ...
    @overload
    async def suggestions(self, **params: Unpack[ShopAppSuggestionsStreamParams]) -> BinaryIO: ...
    @overload
    async def suggestions(self, **params: Unpack[ShopAppSuggestionsTextResponseParams]) -> str: ...
    @overload
    async def suggestions(self, **params: Unpack[ShopAppSuggestionsDefaultParams]) -> ShopAppSuggestionsResponse: ...

class _AsyncShopAppGroup:
    @overload
    async def analysis(self, **params: Unpack[ShopAppAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    async def analysis(self, **params: Unpack[ShopAppAnalysisTextResponseParams]) -> str: ...
    @overload
    async def analysis(self, **params: Unpack[ShopAppAnalysisDefaultParams]) -> ShopAppAnalysisResponse: ...
    @overload
    async def categories(self, **params: Unpack[ShopAppCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ShopAppCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ShopAppCategoriesDefaultParams]) -> ShopAppCategoriesResponse: ...
    @overload
    async def product(self, **params: Unpack[ShopAppProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[ShopAppProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[ShopAppProductDefaultParams]) -> ShopAppProductResponse: ...
    @overload
    async def product_related(self, **params: Unpack[ShopAppProductRelatedStreamParams]) -> BinaryIO: ...
    @overload
    async def product_related(self, **params: Unpack[ShopAppProductRelatedTextResponseParams]) -> str: ...
    @overload
    async def product_related(self, **params: Unpack[ShopAppProductRelatedDefaultParams]) -> ShopAppProductRelatedResponse: ...
    @overload
    async def product_reviews(self, **params: Unpack[ShopAppProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_reviews(self, **params: Unpack[ShopAppProductReviewsTextResponseParams]) -> str: ...
    @overload
    async def product_reviews(self, **params: Unpack[ShopAppProductReviewsDefaultParams]) -> ShopAppProductReviewsResponse: ...
    @overload
    async def product_shop(self, **params: Unpack[ShopAppProductShopStreamParams]) -> BinaryIO: ...
    @overload
    async def product_shop(self, **params: Unpack[ShopAppProductShopTextResponseParams]) -> str: ...
    @overload
    async def product_shop(self, **params: Unpack[ShopAppProductShopDefaultParams]) -> ShopAppProductShopResponse: ...
    @overload
    async def product_variant(self, **params: Unpack[ShopAppProductVariantStreamParams]) -> BinaryIO: ...
    @overload
    async def product_variant(self, **params: Unpack[ShopAppProductVariantTextResponseParams]) -> str: ...
    @overload
    async def product_variant(self, **params: Unpack[ShopAppProductVariantDefaultParams]) -> ShopAppProductVariantResponse: ...
    @overload
    async def product_variants(self, **params: Unpack[ShopAppProductVariantsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_variants(self, **params: Unpack[ShopAppProductVariantsTextResponseParams]) -> str: ...
    @overload
    async def product_variants(self, **params: Unpack[ShopAppProductVariantsDefaultParams]) -> ShopAppProductVariantsResponse: ...
    @overload
    async def search(self, **params: Unpack[ShopAppSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ShopAppSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ShopAppSearchDefaultParams]) -> ShopAppSearchResponse: ...
    @overload
    async def shop(self, **params: Unpack[ShopAppShopStreamParams]) -> BinaryIO: ...
    @overload
    async def shop(self, **params: Unpack[ShopAppShopTextResponseParams]) -> str: ...
    @overload
    async def shop(self, **params: Unpack[ShopAppShopDefaultParams]) -> ShopAppShopResponse: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopAppCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopAppCollectionProductsTextResponseParams]) -> str: ...
    @overload
    async def collection_products(self, **params: Unpack[ShopAppCollectionProductsDefaultParams]) -> ShopAppCollectionProductsResponse: ...
    @overload
    async def shop_locations(self, **params: Unpack[ShopAppShopLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_locations(self, **params: Unpack[ShopAppShopLocationsTextResponseParams]) -> str: ...
    @overload
    async def shop_locations(self, **params: Unpack[ShopAppShopLocationsDefaultParams]) -> ShopAppShopLocationsResponse: ...
    @overload
    async def shop_products(self, **params: Unpack[ShopAppShopProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_products(self, **params: Unpack[ShopAppShopProductsTextResponseParams]) -> str: ...
    @overload
    async def shop_products(self, **params: Unpack[ShopAppShopProductsDefaultParams]) -> ShopAppShopProductsResponse: ...
    @overload
    async def shop_reviews(self, **params: Unpack[ShopAppShopReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_reviews(self, **params: Unpack[ShopAppShopReviewsTextResponseParams]) -> str: ...
    @overload
    async def shop_reviews(self, **params: Unpack[ShopAppShopReviewsDefaultParams]) -> ShopAppShopReviewsResponse: ...
    @overload
    async def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadTextResponseParams]) -> str: ...
    @overload
    async def shop_typeahead(self, **params: Unpack[ShopAppShopTypeaheadDefaultParams]) -> ShopAppShopTypeaheadResponse: ...
    @overload
    async def suggestions(self, **params: Unpack[ShopAppSuggestionsStreamParams]) -> BinaryIO: ...
    @overload
    async def suggestions(self, **params: Unpack[ShopAppSuggestionsTextResponseParams]) -> str: ...
    @overload
    async def suggestions(self, **params: Unpack[ShopAppSuggestionsDefaultParams]) -> ShopAppSuggestionsResponse: ...

ShopAppAnalysisDefaultParams = TypedDict('ShopAppAnalysisDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'limit': NotRequired[int],
    'in_stock': NotRequired[bool],
    'on_sale': NotRequired[bool],
    'deep_search': NotRequired[bool],
}, total=False)

ShopAppAnalysisTextResponseParams = TypedDict('ShopAppAnalysisTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'limit': NotRequired[int],
    'in_stock': NotRequired[bool],
    'on_sale': NotRequired[bool],
    'deep_search': NotRequired[bool],
}, total=False)

ShopAppAnalysisStreamParams = TypedDict('ShopAppAnalysisStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'limit': NotRequired[int],
    'in_stock': NotRequired[bool],
    'on_sale': NotRequired[bool],
    'deep_search': NotRequired[bool],
}, total=False)

ShopAppCategoriesDefaultParams = TypedDict('ShopAppCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

ShopAppCategoriesTextResponseParams = TypedDict('ShopAppCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

ShopAppCategoriesStreamParams = TypedDict('ShopAppCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

ShopAppProductDefaultParams = TypedDict('ShopAppProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'variant_id': NotRequired[str],
}, total=False)

ShopAppProductTextResponseParams = TypedDict('ShopAppProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'variant_id': NotRequired[str],
}, total=False)

ShopAppProductStreamParams = TypedDict('ShopAppProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'variant_id': NotRequired[str],
}, total=False)

ShopAppProductRelatedDefaultParams = TypedDict('ShopAppProductRelatedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppProductRelatedTextResponseParams = TypedDict('ShopAppProductRelatedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppProductRelatedStreamParams = TypedDict('ShopAppProductRelatedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppProductReviewsDefaultParams = TypedDict('ShopAppProductReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppProductReviewsTextResponseParams = TypedDict('ShopAppProductReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppProductReviewsStreamParams = TypedDict('ShopAppProductReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppProductShopDefaultParams = TypedDict('ShopAppProductShopDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

ShopAppProductShopTextResponseParams = TypedDict('ShopAppProductShopTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

ShopAppProductShopStreamParams = TypedDict('ShopAppProductShopStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

ShopAppProductVariantDefaultParams = TypedDict('ShopAppProductVariantDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'selected_options': NotRequired[str],
}, total=False)

ShopAppProductVariantTextResponseParams = TypedDict('ShopAppProductVariantTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'selected_options': NotRequired[str],
}, total=False)

ShopAppProductVariantStreamParams = TypedDict('ShopAppProductVariantStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'selected_options': NotRequired[str],
}, total=False)

ShopAppProductVariantsDefaultParams = TypedDict('ShopAppProductVariantsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'selected_options': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppProductVariantsTextResponseParams = TypedDict('ShopAppProductVariantsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'selected_options': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppProductVariantsStreamParams = TypedDict('ShopAppProductVariantsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'selected_options': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppSearchDefaultParams = TypedDict('ShopAppSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'limit': NotRequired[int],
    'in_stock': NotRequired[bool],
    'on_sale': NotRequired[bool],
    'deep_search': NotRequired[bool],
}, total=False)

ShopAppSearchTextResponseParams = TypedDict('ShopAppSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'limit': NotRequired[int],
    'in_stock': NotRequired[bool],
    'on_sale': NotRequired[bool],
    'deep_search': NotRequired[bool],
}, total=False)

ShopAppSearchStreamParams = TypedDict('ShopAppSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'limit': NotRequired[int],
    'in_stock': NotRequired[bool],
    'on_sale': NotRequired[bool],
    'deep_search': NotRequired[bool],
}, total=False)

ShopAppShopDefaultParams = TypedDict('ShopAppShopDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
}, total=False)

ShopAppShopTextResponseParams = TypedDict('ShopAppShopTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
}, total=False)

ShopAppShopStreamParams = TypedDict('ShopAppShopStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
}, total=False)

ShopAppCollectionProductsDefaultParams = TypedDict('ShopAppCollectionProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
    'collection_id': Required[str],
    'limit': NotRequired[int],
    'sort_by': NotRequired[Literal['MOST_SALES', 'PRICE_LOW_TO_HIGH', 'PRICE_HIGH_TO_LOW', 'RELEVANCE']],
    'in_stock': NotRequired[bool],
}, total=False)

ShopAppCollectionProductsTextResponseParams = TypedDict('ShopAppCollectionProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
    'collection_id': Required[str],
    'limit': NotRequired[int],
    'sort_by': NotRequired[Literal['MOST_SALES', 'PRICE_LOW_TO_HIGH', 'PRICE_HIGH_TO_LOW', 'RELEVANCE']],
    'in_stock': NotRequired[bool],
}, total=False)

ShopAppCollectionProductsStreamParams = TypedDict('ShopAppCollectionProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
    'collection_id': Required[str],
    'limit': NotRequired[int],
    'sort_by': NotRequired[Literal['MOST_SALES', 'PRICE_LOW_TO_HIGH', 'PRICE_HIGH_TO_LOW', 'RELEVANCE']],
    'in_stock': NotRequired[bool],
}, total=False)

ShopAppShopLocationsDefaultParams = TypedDict('ShopAppShopLocationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppShopLocationsTextResponseParams = TypedDict('ShopAppShopLocationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppShopLocationsStreamParams = TypedDict('ShopAppShopLocationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppShopProductsDefaultParams = TypedDict('ShopAppShopProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
    'limit': NotRequired[int],
    'sort_by': NotRequired[Literal['MOST_SALES', 'PRICE_LOW_TO_HIGH', 'PRICE_HIGH_TO_LOW', 'RELEVANCE']],
    'in_stock': NotRequired[bool],
}, total=False)

ShopAppShopProductsTextResponseParams = TypedDict('ShopAppShopProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
    'limit': NotRequired[int],
    'sort_by': NotRequired[Literal['MOST_SALES', 'PRICE_LOW_TO_HIGH', 'PRICE_HIGH_TO_LOW', 'RELEVANCE']],
    'in_stock': NotRequired[bool],
}, total=False)

ShopAppShopProductsStreamParams = TypedDict('ShopAppShopProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
    'limit': NotRequired[int],
    'sort_by': NotRequired[Literal['MOST_SALES', 'PRICE_LOW_TO_HIGH', 'PRICE_HIGH_TO_LOW', 'RELEVANCE']],
    'in_stock': NotRequired[bool],
}, total=False)

ShopAppShopReviewsDefaultParams = TypedDict('ShopAppShopReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppShopReviewsTextResponseParams = TypedDict('ShopAppShopReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppShopReviewsStreamParams = TypedDict('ShopAppShopReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppShopTypeaheadDefaultParams = TypedDict('ShopAppShopTypeaheadDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppShopTypeaheadTextResponseParams = TypedDict('ShopAppShopTypeaheadTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppShopTypeaheadStreamParams = TypedDict('ShopAppShopTypeaheadStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppSuggestionsDefaultParams = TypedDict('ShopAppSuggestionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppSuggestionsTextResponseParams = TypedDict('ShopAppSuggestionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)

ShopAppSuggestionsStreamParams = TypedDict('ShopAppSuggestionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'limit': NotRequired[int],
}, total=False)
