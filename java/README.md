# Crawlora Shop.app API client for Java

The official Java client for Crawlora's hosted Shop.app API. It exposes 16 endpoints covering cross-merchant product discovery, variants, reviews, shops and collections. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-shop-app</artifactId>
  <version>0.2.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-java-console) to get an API key.

```java
import net.crawlora.shop-app.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("query", "coffee grinder"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Shop.app API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-shop-app/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-shop-app)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-java-api-docs)
