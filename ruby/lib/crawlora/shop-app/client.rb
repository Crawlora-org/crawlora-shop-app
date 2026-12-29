require "json"
require "net/http"
require "uri"

module Crawlora
  module ShopApp
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"shop-app-analysis": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-analysis", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "sneakers"}, {"description": "Maximum products to analyze, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": true, "description": "Request in-stock products", "in": "query", "name": "in_stock", "type": "boolean", "x-example": true}, {"default": false, "description": "Request sale products", "in": "query", "name": "on_sale", "type": "boolean", "x-example": false}, {"default": false, "description": "Accepted for compatibility; Shop.app no longer offers a separate deep search mode, so results are unchanged", "in": "query", "name": "deep_search", "type": "boolean", "x-example": false}], "path": "/shop-app/analysis", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "in_stock", "type": "boolean"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "deep_search", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "shop-app-categories": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-categories", "method": "GET", "params": [], "path": "/shop-app/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shop-app-collection-products": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-collection-products", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}, {"description": "Collection id", "in": "path", "name": "collection_id", "required": true, "type": "string", "x-example": "292518002767"}, {"description": "Maximum products, defaults to 30 and supports up to 60", "in": "query", "name": "limit", "type": "integer", "x-example": 30}, {"default": "MOST_SALES", "description": "Sort mode", "enum": ["MOST_SALES", "PRICE_LOW_TO_HIGH", "PRICE_HIGH_TO_LOW", "RELEVANCE"], "in": "query", "name": "sort_by", "type": "string", "x-example": "MOST_SALES"}, {"default": true, "description": "Request in-stock products", "in": "query", "name": "in_stock", "type": "boolean", "x-example": true}], "path": "/shop-app/shops/{handle}/collections/{collection_id}/products", "pathParams": ["handle", "collection_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["MOST_SALES", "PRICE_LOW_TO_HIGH", "PRICE_HIGH_TO_LOW", "RELEVANCE"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "in_stock", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "shop-app-product": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}, {"description": "Variant id", "in": "query", "name": "variant_id", "type": "string", "x-example": "34761278160941"}], "path": "/shop-app/products/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "variant_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "shop-app-product-related": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product-related", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}, {"description": "Maximum products, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/shop-app/products/{id}/related", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-product-reviews": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product-reviews", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}, {"description": "Maximum reviews, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/shop-app/products/{id}/reviews", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-product-shop": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product-shop", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}], "path": "/shop-app/products/{id}/shop", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shop-app-product-variant": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product-variant", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}, {"description": "Selected options JSON object", "in": "query", "name": "selected_options", "type": "string", "x-example": "{\"Colour\":\"Black\",\"Size\":\"7\",\"Width\":\"6E\"}"}], "path": "/shop-app/products/{id}/variant", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "selected_options", "type": "string"}], "security": ["ApiKeyAuth"]}, "shop-app-product-variants": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-product-variants", "method": "GET", "params": [{"description": "Product id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "4596217053229"}, {"description": "Selected options JSON object", "in": "query", "name": "selected_options", "type": "string", "x-example": "{\"Size\":\"7\"}"}, {"description": "Maximum variants, defaults to 50 and supports up to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/shop-app/products/{id}/variants", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "selected_options", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-search": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "sneakers"}, {"description": "Maximum products, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"default": true, "description": "Request in-stock products", "in": "query", "name": "in_stock", "type": "boolean", "x-example": true}, {"default": false, "description": "Request sale products", "in": "query", "name": "on_sale", "type": "boolean", "x-example": false}, {"default": false, "description": "Accepted for compatibility; Shop.app no longer offers a separate deep search mode, so results are unchanged", "in": "query", "name": "deep_search", "type": "boolean", "x-example": false}], "path": "/shop-app/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "in_stock", "type": "boolean"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "deep_search", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "shop-app-shop": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-shop", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}], "path": "/shop-app/shops/{handle}", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shop-app-shop-locations": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-shop-locations", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}, {"description": "Maximum locations, defaults to 10 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/shop-app/shops/{handle}/locations", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-shop-products": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-shop-products", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}, {"description": "Maximum products, defaults to 30 and supports up to 60", "in": "query", "name": "limit", "type": "integer", "x-example": 30}, {"default": "MOST_SALES", "description": "Sort mode", "enum": ["MOST_SALES", "PRICE_LOW_TO_HIGH", "PRICE_HIGH_TO_LOW", "RELEVANCE"], "in": "query", "name": "sort_by", "type": "string", "x-example": "MOST_SALES"}, {"default": true, "description": "Request in-stock products", "in": "query", "name": "in_stock", "type": "boolean", "x-example": true}], "path": "/shop-app/shops/{handle}/products", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["MOST_SALES", "PRICE_LOW_TO_HIGH", "PRICE_HIGH_TO_LOW", "RELEVANCE"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "in_stock", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "shop-app-shop-reviews": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-shop-reviews", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}, {"description": "Maximum reviews, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/shop-app/shops/{handle}/reviews", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-shop-typeahead": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-shop-typeahead", "method": "GET", "params": [{"description": "Shop handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "marcnolan"}, {"description": "Typeahead query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "loafer"}, {"description": "Maximum suggestions, defaults to 20 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/shop-app/shops/{handle}/typeahead", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "shop-app-suggestions": {"bodyParam": null, "bodyRequired": false, "id": "shop-app-suggestions", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "sneakers"}, {"description": "Maximum suggestions, defaults to 10 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/shop-app/suggestions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["shop-app-analysis", "shop-app-categories", "shop-app-collection-products", "shop-app-product", "shop-app-product-related", "shop-app-product-reviews", "shop-app-product-shop", "shop-app-product-variant", "shop-app-product-variants", "shop-app-search", "shop-app-shop", "shop-app-shop-locations", "shop-app-shop-products", "shop-app-shop-reviews", "shop-app-shop-typeahead", "shop-app-suggestions"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-shop-app-ruby/0.2.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('analysis') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-analysis', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-categories', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-product', params, response_type: response_type)
      end
      define_method('product_related') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-product-related', params, response_type: response_type)
      end
      define_method('product_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-product-reviews', params, response_type: response_type)
      end
      define_method('product_shop') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-product-shop', params, response_type: response_type)
      end
      define_method('product_variant') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-product-variant', params, response_type: response_type)
      end
      define_method('product_variants') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-product-variants', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-search', params, response_type: response_type)
      end
      define_method('shop') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-shop', params, response_type: response_type)
      end
      define_method('collection_products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-collection-products', params, response_type: response_type)
      end
      define_method('shop_locations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-shop-locations', params, response_type: response_type)
      end
      define_method('shop_products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-shop-products', params, response_type: response_type)
      end
      define_method('shop_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-shop-reviews', params, response_type: response_type)
      end
      define_method('shop_typeahead') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-shop-typeahead', params, response_type: response_type)
      end
      define_method('suggestions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shop-app-suggestions', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
