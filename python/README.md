# crawlora-jobs — Jobs API client for Python

Python client for Crawlora's hosted Jobs API. It exposes 168 API endpoints covering job search, posting details and apply links across employer sites, public employment services, and job boards. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=jobs-python-homepage) to retrieve public job board data. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora operates independently of the job board providers.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=jobs-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=jobs-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=jobs-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=jobs-python-pricing)

## Install

```sh
python -m pip install crawlora-jobs
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=jobs-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=jobs-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_jobs import JobsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with JobsClient(api_key=api_key) as client:
    result_1 = client.company_search(slug='openai')
    print(result_1)
    result_2 = client.ashby_board(org='openai', include_compensation=True)
    print(result_2)
```

The package also exports `Client` as an alias for `JobsClient`. Operation
methods are available directly in snake_case and through the `jobs`
group. The async package client is `AsyncJobsClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-jobs/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-jobs/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_jobs import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.company_search(slug='openai')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-jobs/blob/main/examples/python.py) for a complete usage example.

## Supported Jobs API endpoints

This package exposes every route below through direct snake_case methods and the `jobs` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-jobs/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/amazon-jobs/categories` | `amazon-jobs-categories` | Amazon Jobs category discovery |
| `GET` | `/amazon-jobs/job` | `amazon-jobs-job` | Amazon Jobs single posting |
| `GET` | `/amazon-jobs/search` | `amazon-jobs-search` | Amazon Jobs search |
| `GET` | `/apple-jobs/job` | `apple-jobs-job` | Apple Jobs single posting |
| `GET` | `/apple-jobs/locations` | `apple-jobs-locations` | Apple Jobs location discovery |
| `GET` | `/apple-jobs/search` | `apple-jobs-search` | Apple Jobs search |
| `GET` | `/arbeidsplassen/ad` | `arbeidsplassen-ad` | Norway NAV job ad |
| `GET` | `/arbeidsplassen/filters` | `arbeidsplassen-filters` | Norway NAV job search filter values |
| `GET` | `/arbeidsplassen/locations` | `arbeidsplassen-locations` | Norway NAV job search locations and postcodes |
| `GET` | `/arbeidsplassen/search` | `arbeidsplassen-search` | Norway NAV job search (arbeidsplassen.nav.no) |
| `GET` | `/arbeitsagentur/employer` | `arbeitsagentur-employer` | Get a German employer presentation |
| `GET` | `/arbeitsagentur/filters` | `arbeitsagentur-filters` | List German job search filter values |
| `GET` | `/arbeitsagentur/internships` | `arbeitsagentur-internships` | Search German internship offers |
| `GET` | `/arbeitsagentur/job` | `arbeitsagentur-job` | Get one German job ad |
| `GET` | `/arbeitsagentur/jobs` | `arbeitsagentur-jobs` | Search German job and apprenticeship ads |
| `GET` | `/arbeitsagentur/occupations` | `arbeitsagentur-occupations` | Search the German occupation catalogue |
| `GET` | `/arbeitsagentur/places` | `arbeitsagentur-places` | Look up German places for a job search |
| `GET` | `/arbeitsagentur/suggest` | `arbeitsagentur-suggest` | Suggest German job search terms |
| `GET` | `/buscadordeempleo/filters` | `buscadordeempleo-filters` | Buscador de Empleo filter discovery |
| `GET` | `/buscadordeempleo/search` | `buscadordeempleo-search` | Buscador de Empleo (Colombia SPE) vacancy search |
| `GET` | `/buscadordeempleo/vacancy` | `buscadordeempleo-vacancy` | Buscador de Empleo vacancy by code |
| `GET` | `/dpsa/circular` | `dpsa-circular` | DPSA vacancy circular sections |
| `GET` | `/dpsa/circulars` | `dpsa-circulars` | South Africa public service vacancy circulars |
| `GET` | `/dpsa/post` | `dpsa-post` | DPSA vacancy circular post |
| `GET` | `/dpsa/posts` | `dpsa-posts` | DPSA vacancy circular posts |
| `GET` | `/eures/filters` | `eures-filters` | EURES filter discovery |
| `GET` | `/eures/job` | `eures-job` | EURES vacancy |
| `GET` | `/eures/locations` | `eures-locations` | EURES locations |
| `GET` | `/eures/occupations` | `eures-occupations` | EURES ESCO occupation lookup |
| `GET` | `/eures/search` | `eures-search` | EURES job search |
| `GET` | `/eures/skills` | `eures-skills` | EURES ESCO skill lookup |
| `GET` | `/eures/stats` | `eures-stats` | EURES statistics |
| `GET` | `/findajob/filters` | `findajob-filters` | UK Find a job filter discovery |
| `GET` | `/findajob/job` | `findajob-job` | UK Find a job job |
| `GET` | `/findajob/locations` | `findajob-locations` | UK Find a job locations |
| `GET` | `/findajob/search` | `findajob-search` | UK Find a job search |
| `GET` | `/google-jobs/job` | `google-jobs-job` | Google Jobs single posting |
| `GET` | `/google-jobs/search` | `google-jobs-search` | Google Jobs search |
| `GET` | `/hellowork/codes` | `hellowork-codes` | Hello Work code lists |
| `GET` | `/hellowork/filters` | `hellowork-filters` | Hello Work filter discovery |
| `GET` | `/hellowork/job` | `hellowork-job` | Hello Work job detail (Japan) |
| `GET` | `/hellowork/search` | `hellowork-search` | Hello Work job search (Japan) |
| `GET` | `/hkies/filters` | `hkies-filters` | Hong Kong iES filter discovery |
| `GET` | `/hkies/job` | `hkies-job` | Hong Kong iES job card |
| `GET` | `/hkies/job-titles` | `hkies-job-titles` | Hong Kong iES job titles of a job type |
| `GET` | `/hkies/search` | `hkies-search` | Hong Kong iES job search |
| `GET` | `/ibm-jobs/filters` | `ibm-jobs-filters` | IBM Jobs filter discovery |
| `GET` | `/ibm-jobs/job` | `ibm-jobs-job` | IBM Jobs single posting |
| `GET` | `/ibm-jobs/search` | `ibm-jobs-search` | IBM Jobs search |
| `GET` | `/indeed/countries` | `indeed-countries` | Indeed country sites |
| `GET` | `/indeed/job` | `indeed-job` | Indeed job detail |
| `GET` | `/indeed/locations/suggest` | `indeed-locations-suggest` | Indeed location suggestions |
| `GET` | `/indeed/search` | `indeed-search` | Indeed job search |
| `GET` | `/iskur/districts` | `iskur-districts` | İŞKUR districts of a province |
| `GET` | `/iskur/filters` | `iskur-filters` | İŞKUR search filter discovery |
| `GET` | `/iskur/job` | `iskur-job` | İŞKUR posting |
| `GET` | `/iskur/occupations` | `iskur-occupations` | İŞKUR occupation lookup |
| `GET` | `/iskur/search` | `iskur-search` | İŞKUR (Türkiye) open job postings search |
| `GET` | `/jobbank/job` | `jobbank-job` | Job Bank (Canada) job posting |
| `GET` | `/jobbank/job-titles/suggest` | `jobbank-job-titles-suggest` | Job Bank (Canada) job-title suggestions |
| `GET` | `/jobbank/job/how-to-apply` | `jobbank-job-how-to-apply` | Job Bank (Canada) posting how-to-apply contact |
| `GET` | `/jobbank/locations/suggest` | `jobbank-locations-suggest` | Job Bank (Canada) city suggestions |
| `GET` | `/jobbank/search` | `jobbank-search` | Job Bank (Canada) job search |
| `GET` | `/jobbank/search/facets` | `jobbank-search-facets` | Job Bank (Canada) search filters and counts |
| `GET` | `/jobroom/job` | `jobroom-job` | Job-Room (Switzerland) job ad |
| `GET` | `/jobroom/localities/suggest` | `jobroom-localities-suggest` | Job-Room (Switzerland) place suggestions |
| `GET` | `/jobroom/occupations/labels` | `jobroom-occupation-labels` | Job-Room (Switzerland) occupation code labels |
| `GET` | `/jobroom/occupations/suggest` | `jobroom-occupations-suggest` | Job-Room (Switzerland) occupation suggestions |
| `GET` | `/jobroom/search` | `jobroom-search` | Job-Room (Switzerland) job search |
| `GET` | `/jobroom/search/filters` | `jobroom-search-filters` | Job-Room (Switzerland) search filter values |
| `GET` | `/jobs/ashby/board` | `jobs-ashby-board` | List an organization's Ashby job board |
| `GET` | `/jobs/company-search` | `jobs-company-search` | Find which ATS a company uses by slug |
| `GET` | `/jobs/eightfold/board` | `jobs-eightfold-board` | List an Eightfold tenant's job board |
| `GET` | `/jobs/eightfold/job` | `jobs-eightfold-job` | Get a single Eightfold position |
| `GET` | `/jobs/gem/board` | `jobs-gem-board` | List a company's Gem job board |
| `GET` | `/jobs/greenhouse/board` | `jobs-greenhouse-board` | List a company's Greenhouse job board |
| `GET` | `/jobs/greenhouse/job` | `jobs-greenhouse-job` | Get a single Greenhouse job |
| `GET` | `/jobs/gupy/board` | `jobs-gupy-board` | List a company's Gupy career page |
| `GET` | `/jobs/gupy/job` | `jobs-gupy-job` | Get a single Gupy job |
| `GET` | `/jobs/hiring-signals` | `jobs-hiring-signals` | Aggregate hiring signals for a company's board |
| `GET` | `/jobs/icims/board` | `jobs-icims-board` | List an iCIMS tenant's job board |
| `GET` | `/jobs/icims/job` | `jobs-icims-job` | Get a single iCIMS job |
| `GET` | `/jobs/lever/posting` | `jobs-lever-posting` | Get a single Lever posting |
| `GET` | `/jobs/lever/postings` | `jobs-lever-postings` | List a company's Lever postings |
| `GET` | `/jobs/oracle/board` | `jobs-oracle-board` | List an Oracle Recruiting (ORC) tenant's job board |
| `GET` | `/jobs/oracle/job` | `jobs-oracle-job` | Get a single Oracle Recruiting (ORC) requisition |
| `GET` | `/jobs/personio/feed` | `jobs-personio-feed` | List a company's Personio job board |
| `GET` | `/jobs/phenom/board` | `jobs-phenom-board` | Search a Phenom People tenant's job board |
| `GET` | `/jobs/phenom/job` | `jobs-phenom-job` | Get a single Phenom People job |
| `GET` | `/jobs/pinpoint/board` | `jobs-pinpoint-board` | List a tenant's Pinpoint job board |
| `GET` | `/jobs/recruitee/offer` | `jobs-recruitee-offer` | Get a single Recruitee offer |
| `GET` | `/jobs/recruitee/offers` | `jobs-recruitee-offers` | List a company's Recruitee offers |
| `GET` | `/jobs/rippling/board` | `jobs-rippling-board` | List a company's Rippling job board |
| `GET` | `/jobs/rippling/job` | `jobs-rippling-job` | Get a single Rippling job |
| `GET` | `/jobs/smartrecruiters/posting` | `jobs-smartrecruiters-posting` | Get a single SmartRecruiters posting |
| `GET` | `/jobs/smartrecruiters/postings` | `jobs-smartrecruiters-postings` | List a company's SmartRecruiters postings |
| `GET` | `/jobs/teamtailor/jobs` | `jobs-teamtailor-jobs` | List a company's Teamtailor job board |
| `GET` | `/jobs/ukg/board` | `jobs-ukg-board` | List a UKG Pro Recruiting tenant's job board |
| `GET` | `/jobs/workable/posting` | `jobs-workable-posting` | Get a single Workable posting |
| `GET` | `/jobs/workable/postings` | `jobs-workable-postings` | List a company's Workable postings |
| `GET` | `/jobs/workday/board` | `jobs-workday-board` | List a Workday tenant's job board |
| `GET` | `/jobs/workday/job` | `jobs-workday-job` | Get a single Workday job |
| `GET` | `/jobtech/ad` | `jobtech-ad` | Get one Swedish Platsbanken job ad |
| `GET` | `/jobtech/complete` | `jobtech-complete` | Complete a Swedish job ad search term |
| `GET` | `/jobtech/search` | `jobtech-search` | Search Swedish Platsbanken job ads |
| `GET` | `/jobtech/taxonomy/autocomplete` | `jobtech-taxonomy-autocomplete` | Find JobTech Taxonomy concepts by text |
| `GET` | `/jobtech/taxonomy/concepts` | `jobtech-taxonomy-concepts` | List or look up JobTech Taxonomy concepts |
| `GET` | `/jobtech/taxonomy/types` | `jobtech-taxonomy-types` | List JobTech Taxonomy concept types |
| `GET` | `/jobtech/taxonomy/versions` | `jobtech-taxonomy-versions` | List JobTech Taxonomy versions |
| `GET` | `/karirhub/codes` | `karirhub-codes` | Karirhub code lists |
| `GET` | `/karirhub/search` | `karirhub-search` | Karirhub (Kemnaker Indonesia) vacancy search |
| `GET` | `/karirhub/skills` | `karirhub-skills` | Karirhub skill lookup |
| `GET` | `/karirhub/vacancy` | `karirhub-vacancy` | Karirhub vacancy |
| `GET` | `/meta-jobs/job` | `meta-jobs-job` | Meta Jobs single posting |
| `GET` | `/meta-jobs/list` | `meta-jobs-list` | Meta Jobs catalog listing |
| `GET` | `/meta-jobs/search` | `meta-jobs-search` | Meta Jobs search |
| `GET` | `/mpsv/codelists` | `mpsv-codelists` | Czech Labour Office codelists (MPSV) |
| `GET` | `/mpsv/districts` | `mpsv-districts` | Czech districts (MPSV) |
| `GET` | `/mpsv/job` | `mpsv-job` | Czech Labour Office vacancy (MPSV) |
| `GET` | `/mpsv/municipalities` | `mpsv-municipalities` | Czech municipalities by district (MPSV) |
| `GET` | `/mpsv/regions` | `mpsv-regions` | Czech regions (MPSV) |
| `GET` | `/mpsv/search` | `mpsv-search` | Czech Labour Office vacancy search (MPSV) |
| `GET` | `/mycareersfuture/companies/search` | `mycareersfuture-companies-search` | MyCareersFuture (Singapore) company search |
| `GET` | `/mycareersfuture/company` | `mycareersfuture-company` | MyCareersFuture (Singapore) company profile |
| `GET` | `/mycareersfuture/company/jobs` | `mycareersfuture-company-jobs` | MyCareersFuture (Singapore) company job list |
| `GET` | `/mycareersfuture/job` | `mycareersfuture-job` | MyCareersFuture (Singapore) job posting |
| `GET` | `/mycareersfuture/job-titles/suggest` | `mycareersfuture-job-titles-suggest` | MyCareersFuture (Singapore) job-title suggestions |
| `GET` | `/mycareersfuture/search` | `mycareersfuture-search` | MyCareersFuture (Singapore) job search |
| `GET` | `/mycareersfuture/search/filters` | `mycareersfuture-search-filters` | MyCareersFuture (Singapore) search filter values |
| `GET` | `/mycareersfuture/skills/suggest` | `mycareersfuture-skills-suggest` | MyCareersFuture (Singapore) skill suggestions |
| `GET` | `/mymsd/filters` | `mymsd-filters` | MyMSD Jobs filter discovery |
| `GET` | `/mymsd/job` | `mymsd-job` | MyMSD Jobs vacancy |
| `GET` | `/mymsd/locations` | `mymsd-locations` | MyMSD Jobs location lookup |
| `GET` | `/mymsd/search` | `mymsd-search` | MyMSD Jobs (Work and Income NZ) job search |
| `GET` | `/ncs/filters` | `ncs-filters` | NCS search filter discovery |
| `GET` | `/ncs/functional-areas` | `ncs-functional-areas` | NCS functional areas and roles |
| `GET` | `/ncs/international` | `ncs-international` | NCS international jobs |
| `GET` | `/ncs/job` | `ncs-job` | NCS job |
| `GET` | `/ncs/search` | `ncs-search` | NCS (National Career Service, India) job search |
| `GET` | `/ncs/suggest` | `ncs-suggest` | NCS job title and location autocomplete |
| `GET` | `/neaims/filters` | `neaims-filters` | NEAIMS (Kenya) filter discovery |
| `GET` | `/neaims/job` | `neaims-job` | NEAIMS (Kenya) job advert |
| `GET` | `/neaims/search` | `neaims-search` | NEAIMS (Kenya) job advert search |
| `GET` | `/neaims/similar` | `neaims-similar` | NEAIMS (Kenya) similar job adverts |
| `GET` | `/taiwanjobs/codes` | `taiwanjobs-codes` | Taiwan Jobs code lookups |
| `GET` | `/taiwanjobs/filters` | `taiwanjobs-filters` | Taiwan Jobs search filter discovery |
| `GET` | `/taiwanjobs/job` | `taiwanjobs-job` | Taiwan Jobs (台灣就業通) vacancy |
| `GET` | `/taiwanjobs/search` | `taiwanjobs-search` | Taiwan Jobs (台灣就業通) job search |
| `GET` | `/tesla-jobs/job` | `tesla-jobs-job` | Tesla Jobs single posting |
| `GET` | `/tesla-jobs/list` | `tesla-jobs-list` | Tesla Jobs listing |
| `GET` | `/tyomarkkinatori/codes` | `tyomarkkinatori-codes` | Finland Job Market Finland codelists |
| `GET` | `/tyomarkkinatori/job` | `tyomarkkinatori-job` | Finland Job Market Finland job posting |
| `GET` | `/tyomarkkinatori/occupations` | `tyomarkkinatori-occupations` | Finland Job Market Finland occupation tree (ISCO) |
| `GET` | `/tyomarkkinatori/search` | `tyomarkkinatori-search` | Finland Job Market Finland (Työmarkkinatori) job search |
| `GET` | `/usajobs/filters` | `usajobs-filters` | USAJOBS filter discovery |
| `GET` | `/usajobs/job` | `usajobs-job` | USAJOBS job announcement |
| `GET` | `/usajobs/search` | `usajobs-search` | USAJOBS job search |
| `GET` | `/usajobs/suggest` | `usajobs-suggest` | USAJOBS search suggestions |
| `GET` | `/work24/codes` | `work24-codes` | Work24 code lists |
| `GET` | `/work24/filters` | `work24-filters` | Work24 filter discovery |
| `GET` | `/work24/job` | `work24-job` | Work24 vacancy (Korea) |
| `GET` | `/work24/search` | `work24-search` | Work24 job search (Korea) |
| `GET` | `/workforceaustralia/filters` | `workforceaustralia-filters` | Workforce Australia filter discovery |
| `GET` | `/workforceaustralia/in-demand` | `workforceaustralia-in-demand` | Workforce Australia jobs in demand |
| `GET` | `/workforceaustralia/job` | `workforceaustralia-job` | Workforce Australia vacancy |
| `GET` | `/workforceaustralia/occupations` | `workforceaustralia-occupations` | Workforce Australia occupations by industry |
| `GET` | `/workforceaustralia/search` | `workforceaustralia-search` | Workforce Australia job search |
| `GET` | `/workforceaustralia/suggest` | `workforceaustralia-suggest` | Workforce Australia keyword suggestions |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
