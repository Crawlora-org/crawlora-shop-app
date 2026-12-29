# Shop.app clients for Crawlora

Official Crawlora client packages for the hosted Shop.app API. Access 16 API endpoints covering cross-merchant product discovery, variants, reviews, shops and collections from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Shop.app locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Shop.app or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/shop-app`](javascript/README.md)
- Python: [`crawlora-shop-app`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-shop-app`](go.mod)
- Ruby: [`crawlora-shop-app`](ruby/README.md)
- Java: [`net.crawlora:crawlora-shop-app:0.2.0`](java/README.md)
- PHP: [`crawlora/shop-app`](php/README.md)
- Rust: [`crawlora-shop-app`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 16 selected public Shop.app API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
