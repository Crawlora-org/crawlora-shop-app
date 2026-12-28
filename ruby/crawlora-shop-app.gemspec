require_relative "lib/crawlora/shop-app/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-shop-app"
  spec.version = Crawlora::ShopApp::VERSION
  spec.summary = "Shop.app API client for Crawlora (16 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Shop.app API. Access cross-merchant product discovery, variants, reviews, shops and collections. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shop-app-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-shop-app", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-shop-app/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
