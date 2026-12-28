use crawlora_shop_app::{Client, ShopAppSearchParams, ModelShopappSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .shop_app
        .search(ShopAppSearchParams {
            query: Some("coffee grinder".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelShopappSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
