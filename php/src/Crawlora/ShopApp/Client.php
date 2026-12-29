<?php

declare(strict_types=1);

namespace Crawlora\ShopApp;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'shop-app';
    public const VERSION = '0.2.0';
    public const OPERATION_COUNT = 16;
    public const OPERATION_IDS = ["shop-app-analysis", "shop-app-categories", "shop-app-collection-products", "shop-app-product", "shop-app-product-related", "shop-app-product-reviews", "shop-app-product-shop", "shop-app-product-variant", "shop-app-product-variants", "shop-app-search", "shop-app-shop", "shop-app-shop-locations", "shop-app-shop-products", "shop-app-shop-reviews", "shop-app-shop-typeahead", "shop-app-suggestions"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"shop-app-analysis": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-analysis", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "sneakers"}, {"description": "Maximum products to analyze, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": true, "description": "Request in-stock products", "in": "query", "name": "in_stock", "type": "boolean", "x-example": true}, {"default": false, "description": "Request sale products", "in": "query", "name": "on_sale", "type": "boolean", "x-example": false}, {"default": false, "description": "Accepted for compatibility; Shop.app no longer offers a separate deep search mode, so results are unchanged", "in": "query", "name": "deep_search", "type": "boolean", "x-example": false}], "path": "/shop-app/analysis", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "in_stock", "type": "boolean"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "deep_search", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "shop-app-categories": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-categories", "method": "GET", "params": [], "path": "/shop-app/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shop-app-collection-products": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-collection-products", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}, {"description": "Collection id", "in": "path", "name": "collection_id", "required": true, "type": "string", "x-example": "292518002767"}, {"description": "Maximum products, defaults to 30 and supports up to 60", "in": "query", "name": "limit", "type": "integer", "x-example": 30}, {"default": "MOST_SALES", "description": "Sort mode", "enum": ["MOST_SALES", "PRICE_LOW_TO_HIGH", "PRICE_HIGH_TO_LOW", "RELEVANCE"], "in": "query", "name": "sort_by", "type": "string", "x-example": "MOST_SALES"}, {"default": true, "description": "Request in-stock products", "in": "query", "name": "in_stock", "type": "boolean", "x-example": true}], "path": "/shop-app/shops/{handle}/collections/{collection_id}/products", "pathParams": ["handle", "collection_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["MOST_SALES", "PRICE_LOW_TO_HIGH", "PRICE_HIGH_TO_LOW", "RELEVANCE"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "in_stock", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "shop-app-product": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}, {"description": "Variant id", "in": "query", "name": "variant_id", "type": "string", "x-example": "34761278160941"}], "path": "/shop-app/products/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "variant_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "shop-app-product-related": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product-related", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}, {"description": "Maximum products, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/shop-app/products/{id}/related", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-product-reviews": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product-reviews", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}, {"description": "Maximum reviews, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/shop-app/products/{id}/reviews", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-product-shop": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product-shop", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}], "path": "/shop-app/products/{id}/shop", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shop-app-product-variant": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product-variant", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}, {"description": "Selected options JSON object", "in": "query", "name": "selected_options", "type": "string", "x-example": "{\"Colour\":\"Black\",\"Size\":\"7\",\"Width\":\"6E\"}"}], "path": "/shop-app/products/{id}/variant", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "selected_options", "type": "string"}], "security": ["ApiKeyAuth"]}, "shop-app-product-variants": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product-variants", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}, {"description": "Selected options JSON object", "in": "query", "name": "selected_options", "type": "string", "x-example": "{\"Size\":\"7\"}"}, {"description": "Maximum variants, defaults to 50 and supports up to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/shop-app/products/{id}/variants", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "selected_options", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-search": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "sneakers"}, {"description": "Maximum products, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": true, "description": "Request in-stock products", "in": "query", "name": "in_stock", "type": "boolean", "x-example": true}, {"default": false, "description": "Request sale products", "in": "query", "name": "on_sale", "type": "boolean", "x-example": false}, {"default": false, "description": "Accepted for compatibility; Shop.app no longer offers a separate deep search mode, so results are unchanged", "in": "query", "name": "deep_search", "type": "boolean", "x-example": false}], "path": "/shop-app/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "in_stock", "type": "boolean"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "deep_search", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "shop-app-shop": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-shop", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}], "path": "/shop-app/shops/{handle}", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shop-app-shop-locations": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-shop-locations", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}, {"description": "Maximum locations, defaults to 10 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/shop-app/shops/{handle}/locations", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-shop-products": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-shop-products", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}, {"description": "Maximum products, defaults to 30 and supports up to 60", "in": "query", "name": "limit", "type": "integer", "x-example": 30}, {"default": "MOST_SALES", "description": "Sort mode", "enum": ["MOST_SALES", "PRICE_LOW_TO_HIGH", "PRICE_HIGH_TO_LOW", "RELEVANCE"], "in": "query", "name": "sort_by", "type": "string", "x-example": "MOST_SALES"}, {"default": true, "description": "Request in-stock products", "in": "query", "name": "in_stock", "type": "boolean", "x-example": true}], "path": "/shop-app/shops/{handle}/products", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["MOST_SALES", "PRICE_LOW_TO_HIGH", "PRICE_HIGH_TO_LOW", "RELEVANCE"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "in_stock", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "shop-app-shop-reviews": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-shop-reviews", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}, {"description": "Maximum reviews, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/shop-app/shops/{handle}/reviews", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-shop-typeahead": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-shop-typeahead", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}, {"description": "Typeahead query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "loafer"}, {"description": "Maximum suggestions, defaults to 20 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/shop-app/shops/{handle}/typeahead", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-suggestions": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-suggestions", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "sneakers"}, {"description": "Maximum suggestions, defaults to 10 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/shop-app/suggestions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-shop-app-php/0.2.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function analysis(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-analysis", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-categories", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-product", $params, $responseType);
    }
    public function product_related(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-product-related", $params, $responseType);
    }
    public function product_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-product-reviews", $params, $responseType);
    }
    public function product_shop(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-product-shop", $params, $responseType);
    }
    public function product_variant(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-product-variant", $params, $responseType);
    }
    public function product_variants(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-product-variants", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-search", $params, $responseType);
    }
    public function shop(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-shop", $params, $responseType);
    }
    public function collection_products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-collection-products", $params, $responseType);
    }
    public function shop_locations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-shop-locations", $params, $responseType);
    }
    public function shop_products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-shop-products", $params, $responseType);
    }
    public function shop_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-shop-reviews", $params, $responseType);
    }
    public function shop_typeahead(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-shop-typeahead", $params, $responseType);
    }
    public function suggestions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shop-app-suggestions", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
