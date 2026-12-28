# Crawlora Shop.app API client for PHP (`crawlora/shop-app`)

This PHP package calls Crawlora's hosted Shop.app API at `https://api.crawlora.net/api/v1`. It exposes 16 endpoints covering cross-merchant product discovery, variants, reviews, shops and collections. It does not call or scrape Shop.app directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-php-pricing)

## Install

```sh
composer require crawlora/shop-app
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\ShopApp\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("shop-app-search", ['query' => 'coffee grinder', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 16 API operations.

## Supported Shop.app API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-shop-app/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/shop-app/analysis` | `shop-app-analysis` | Analyze Shop.app query results |
| `GET` | `/shop-app/categories` | `shop-app-categories` | List Shop.app categories |
| `GET` | `/shop-app/products/{id}` | `shop-app-product` | Get Shop.app product |
| `GET` | `/shop-app/products/{id}/related` | `shop-app-product-related` | List Shop.app related products |
| `GET` | `/shop-app/products/{id}/reviews` | `shop-app-product-reviews` | List Shop.app product reviews |
| `GET` | `/shop-app/products/{id}/shop` | `shop-app-product-shop` | Get the Shop.app shop for a product |
| `GET` | `/shop-app/products/{id}/variant` | `shop-app-product-variant` | Get a Shop.app product variant by selected options |
| `GET` | `/shop-app/products/{id}/variants` | `shop-app-product-variants` | List Shop.app product variants |
| `GET` | `/shop-app/search` | `shop-app-search` | Search Shop.app products |
| `GET` | `/shop-app/shops/{handle}` | `shop-app-shop` | Get Shop.app shop |
| `GET` | `/shop-app/shops/{handle}/collections/{collection_id}/products` | `shop-app-collection-products` | List Shop.app collection products |
| `GET` | `/shop-app/shops/{handle}/locations` | `shop-app-shop-locations` | List Shop.app shop locations |
| `GET` | `/shop-app/shops/{handle}/products` | `shop-app-shop-products` | List Shop.app shop products |
| `GET` | `/shop-app/shops/{handle}/reviews` | `shop-app-shop-reviews` | List Shop.app shop reviews |
| `GET` | `/shop-app/shops/{handle}/typeahead` | `shop-app-shop-typeahead` | Suggest products and collections inside a Shop.app shop |
| `GET` | `/shop-app/suggestions` | `shop-app-suggestions` | Suggest Shop.app searches |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-shop-app). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-shop-app/blob/main/docs/usage.md).
