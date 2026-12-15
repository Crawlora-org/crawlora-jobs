use crawlora_jobs::{Client, JobsCompanySearchParams, ModelJobsSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .jobs
        .company_search(JobsCompanySearchParams {
            slug: Some("openai".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelJobsSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
