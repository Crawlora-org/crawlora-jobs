require_relative "lib/crawlora/jobs/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-jobs"
  spec.version = Crawlora::Jobs::VERSION
  spec.summary = "Jobs API client for Crawlora (168 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Jobs API. Access job search, posting details and apply links across employer sites, public employment services, and job boards. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=jobs-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-jobs", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-jobs/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
