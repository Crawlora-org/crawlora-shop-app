import { ShopAppClient } from "../src/index.js";

const client = new ShopAppClient({ apiKey: "test-key" });
void client.analysis({"query": "sample"});
void client.request("shop-app-analysis", {"query": "sample"});
const streamResponse: Promise<Response> = client.request("shop-app-analysis", {"query": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("shop-app-analysis", {"query": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.analysis({"query": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("shop-app-analysis", {"query": "sample", "limit": 1, "in_stock": true, "on_sale": true, "deep_search": true}, { responseType: "text" });
const rawText: Promise<string> = client.request("shop-app-analysis", {"query": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("shop-app-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.analysis();
