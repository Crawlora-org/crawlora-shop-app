import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class ShopAppClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  analysis(params: OperationParamsMap["shop-app-analysis"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["shop-app-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  product(params: OperationParamsMap["shop-app-product"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productRelated(params: OperationParamsMap["shop-app-product-related"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productReviews(params: OperationParamsMap["shop-app-product-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productShop(params: OperationParamsMap["shop-app-product-shop"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productVariant(params: OperationParamsMap["shop-app-product-variant"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productVariants(params: OperationParamsMap["shop-app-product-variants"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["shop-app-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  shop(params: OperationParamsMap["shop-app-shop"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionProducts(params: OperationParamsMap["shop-app-collection-products"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  shopLocations(params: OperationParamsMap["shop-app-shop-locations"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  shopProducts(params: OperationParamsMap["shop-app-shop-products"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  shopReviews(params: OperationParamsMap["shop-app-shop-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  shopTypeahead(params: OperationParamsMap["shop-app-shop-typeahead"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggestions(params: OperationParamsMap["shop-app-suggestions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  analysis(params: OperationParamsMap["shop-app-analysis"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["shop-app-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  product(params: OperationParamsMap["shop-app-product"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productRelated(params: OperationParamsMap["shop-app-product-related"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productReviews(params: OperationParamsMap["shop-app-product-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productShop(params: OperationParamsMap["shop-app-product-shop"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productVariant(params: OperationParamsMap["shop-app-product-variant"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productVariants(params: OperationParamsMap["shop-app-product-variants"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["shop-app-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  shop(params: OperationParamsMap["shop-app-shop"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionProducts(params: OperationParamsMap["shop-app-collection-products"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  shopLocations(params: OperationParamsMap["shop-app-shop-locations"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  shopProducts(params: OperationParamsMap["shop-app-shop-products"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  shopReviews(params: OperationParamsMap["shop-app-shop-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  shopTypeahead(params: OperationParamsMap["shop-app-shop-typeahead"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggestions(params: OperationParamsMap["shop-app-suggestions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  analysis(...args: OperationRequestArgs<"shop-app-analysis">): Promise<OperationResponseMap["shop-app-analysis"]>;
  categories(...args: OperationRequestArgs<"shop-app-categories">): Promise<OperationResponseMap["shop-app-categories"]>;
  product(...args: OperationRequestArgs<"shop-app-product">): Promise<OperationResponseMap["shop-app-product"]>;
  productRelated(...args: OperationRequestArgs<"shop-app-product-related">): Promise<OperationResponseMap["shop-app-product-related"]>;
  productReviews(...args: OperationRequestArgs<"shop-app-product-reviews">): Promise<OperationResponseMap["shop-app-product-reviews"]>;
  productShop(...args: OperationRequestArgs<"shop-app-product-shop">): Promise<OperationResponseMap["shop-app-product-shop"]>;
  productVariant(...args: OperationRequestArgs<"shop-app-product-variant">): Promise<OperationResponseMap["shop-app-product-variant"]>;
  productVariants(...args: OperationRequestArgs<"shop-app-product-variants">): Promise<OperationResponseMap["shop-app-product-variants"]>;
  search(...args: OperationRequestArgs<"shop-app-search">): Promise<OperationResponseMap["shop-app-search"]>;
  shop(...args: OperationRequestArgs<"shop-app-shop">): Promise<OperationResponseMap["shop-app-shop"]>;
  collectionProducts(...args: OperationRequestArgs<"shop-app-collection-products">): Promise<OperationResponseMap["shop-app-collection-products"]>;
  shopLocations(...args: OperationRequestArgs<"shop-app-shop-locations">): Promise<OperationResponseMap["shop-app-shop-locations"]>;
  shopProducts(...args: OperationRequestArgs<"shop-app-shop-products">): Promise<OperationResponseMap["shop-app-shop-products"]>;
  shopReviews(...args: OperationRequestArgs<"shop-app-shop-reviews">): Promise<OperationResponseMap["shop-app-shop-reviews"]>;
  shopTypeahead(...args: OperationRequestArgs<"shop-app-shop-typeahead">): Promise<OperationResponseMap["shop-app-shop-typeahead"]>;
  suggestions(...args: OperationRequestArgs<"shop-app-suggestions">): Promise<OperationResponseMap["shop-app-suggestions"]>;
}
export { ShopAppClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default ShopAppClient;
