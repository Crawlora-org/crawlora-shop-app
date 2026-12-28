import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ShopAppClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-shop-app-js/0.1.0" });
    this["analysis"] = (...args) => this.request("shop-app-analysis", ...args);
    this["categories"] = (...args) => this.request("shop-app-categories", ...args);
    this["product"] = (...args) => this.request("shop-app-product", ...args);
    this["productRelated"] = (...args) => this.request("shop-app-product-related", ...args);
    this["productReviews"] = (...args) => this.request("shop-app-product-reviews", ...args);
    this["productShop"] = (...args) => this.request("shop-app-product-shop", ...args);
    this["productVariant"] = (...args) => this.request("shop-app-product-variant", ...args);
    this["productVariants"] = (...args) => this.request("shop-app-product-variants", ...args);
    this["search"] = (...args) => this.request("shop-app-search", ...args);
    this["shop"] = (...args) => this.request("shop-app-shop", ...args);
    this["collectionProducts"] = (...args) => this.request("shop-app-collection-products", ...args);
    this["shopLocations"] = (...args) => this.request("shop-app-shop-locations", ...args);
    this["shopProducts"] = (...args) => this.request("shop-app-shop-products", ...args);
    this["shopReviews"] = (...args) => this.request("shop-app-shop-reviews", ...args);
    this["shopTypeahead"] = (...args) => this.request("shop-app-shop-typeahead", ...args);
    this["suggestions"] = (...args) => this.request("shop-app-suggestions", ...args);
  }
}

export { ShopAppClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ShopAppClient;
