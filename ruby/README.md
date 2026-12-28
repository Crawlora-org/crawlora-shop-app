# Crawlora Shop.app API client for Ruby (`crawlora-shop-app`)

This Ruby gem calls Crawlora's hosted Shop.app API at `https://api.crawlora.net/api/v1`. It exposes 16 endpoints covering cross-merchant product discovery, variants, reviews, shops and collections; it does not call or scrape Shop.app directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-ruby-pricing)

## Install

```ruby
gem "crawlora-shop-app"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/shop-app"

client = Crawlora::ShopApp::Client.new
result = client.request("shop-app-search", JSON.parse("{\"query\": \"coffee grinder\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 16 API operations.

```ruby
client = Crawlora::ShopApp::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Shop.app API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-shop-app/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-shop-app) for account setup, the API operation reference, and release history.
