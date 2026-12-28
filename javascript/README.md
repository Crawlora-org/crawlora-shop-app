# @crawlora-org/shop-app — Shop.app API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Shop.app API.
It exposes 16 API endpoints for cross-merchant product discovery, variants, reviews, shops and collections through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-javascript-homepage). It does not run a browser or scrape Shop.app locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Shop.app or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-javascript-pricing)

## Install

```sh
npm install @crawlora-org/shop-app
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { ShopAppClient } from "@crawlora-org/shop-app";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ShopAppClient({ apiKey });
const result1 = await client.search({ query: "coffee grinder", limit: 3 });
console.log(result1);
const result2 = await client.categories({});
console.log(result2);
```

The client also exports `Client` as an alias for `ShopAppClient`. Operation
methods are available directly in camelCase and through the `shop-app`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-shop-app/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-shop-app/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Shop.app API endpoints

This package exposes each route below as a direct method and through the `shop-app` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-shop-app/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
