"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class JobsClient(CrawloraClient):
    """Synchronous Jobs API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-jobs-python/0.1.0')
        super().__init__(*args, **kwargs)

    def amazon_jobs_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('amazon-jobs-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def amazon_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('amazon-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def amazon_jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('amazon-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_jobs_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-jobs-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    def apple_jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeidsplassen_ad(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeidsplassen-ad', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeidsplassen_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeidsplassen-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeidsplassen_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeidsplassen-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeidsplassen_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeidsplassen-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeitsagentur_employer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeitsagentur-employer', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeitsagentur_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeitsagentur-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeitsagentur_internships(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeitsagentur-internships', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeitsagentur_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeitsagentur-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeitsagentur_jobs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeitsagentur-jobs', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeitsagentur_occupations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeitsagentur-occupations', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeitsagentur_places(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeitsagentur-places', params, response_type=response_type, timeout=timeout, headers=headers)

    def arbeitsagentur_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('arbeitsagentur-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def buscadordeempleo_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('buscadordeempleo-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def buscadordeempleo_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('buscadordeempleo-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def buscadordeempleo_vacancy(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('buscadordeempleo-vacancy', params, response_type=response_type, timeout=timeout, headers=headers)

    def dpsa_circular(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dpsa-circular', params, response_type=response_type, timeout=timeout, headers=headers)

    def dpsa_circulars(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dpsa-circulars', params, response_type=response_type, timeout=timeout, headers=headers)

    def dpsa_post(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dpsa-post', params, response_type=response_type, timeout=timeout, headers=headers)

    def dpsa_posts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dpsa-posts', params, response_type=response_type, timeout=timeout, headers=headers)

    def eures_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eures-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def eures_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eures-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def eures_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eures-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    def eures_occupations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eures-occupations', params, response_type=response_type, timeout=timeout, headers=headers)

    def eures_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eures-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def eures_skills(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eures-skills', params, response_type=response_type, timeout=timeout, headers=headers)

    def eures_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('eures-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def findajob_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('findajob-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def findajob_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('findajob-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def findajob_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('findajob-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    def findajob_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('findajob-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def google_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('google-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def google_jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('google-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def hellowork_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hellowork-codes', params, response_type=response_type, timeout=timeout, headers=headers)

    def hellowork_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hellowork-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def hellowork_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hellowork-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def hellowork_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hellowork-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def hkies_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hkies-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def hkies_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hkies-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def hkies_job_titles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hkies-job-titles', params, response_type=response_type, timeout=timeout, headers=headers)

    def hkies_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hkies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def ibm_jobs_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ibm-jobs-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def ibm_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ibm-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def ibm_jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ibm-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def indeed_countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('indeed-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    def indeed_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('indeed-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def indeed_locations_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('indeed-locations-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def indeed_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('indeed-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def iskur_districts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('iskur-districts', params, response_type=response_type, timeout=timeout, headers=headers)

    def iskur_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('iskur-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def iskur_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('iskur-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def iskur_occupations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('iskur-occupations', params, response_type=response_type, timeout=timeout, headers=headers)

    def iskur_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('iskur-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobbank_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobbank-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobbank_job_titles_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobbank-job-titles-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobbank_job_how_to_apply(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobbank-job-how-to-apply', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobbank_locations_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobbank-locations-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobbank_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobbank-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobbank_search_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobbank-search-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobroom_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobroom-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobroom_localities_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobroom-localities-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobroom_occupation_labels(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobroom-occupation-labels', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobroom_occupations_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobroom-occupations-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobroom_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobroom-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobroom_search_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobroom-search-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def ashby_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-ashby-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def company_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-company-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def eightfold_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-eightfold-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def eightfold_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-eightfold-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def gem_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-gem-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def greenhouse_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-greenhouse-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def greenhouse_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-greenhouse-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def gupy_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-gupy-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def gupy_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-gupy-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def hiring_signals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-hiring-signals', params, response_type=response_type, timeout=timeout, headers=headers)

    def icims_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-icims-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def icims_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-icims-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def lever_posting(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-lever-posting', params, response_type=response_type, timeout=timeout, headers=headers)

    def lever_postings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-lever-postings', params, response_type=response_type, timeout=timeout, headers=headers)

    def oracle_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-oracle-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def oracle_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-oracle-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def personio_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-personio-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def phenom_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-phenom-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def phenom_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-phenom-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def pinpoint_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-pinpoint-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def recruitee_offer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-recruitee-offer', params, response_type=response_type, timeout=timeout, headers=headers)

    def recruitee_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-recruitee-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    def rippling_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-rippling-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def rippling_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-rippling-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def smartrecruiters_posting(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-smartrecruiters-posting', params, response_type=response_type, timeout=timeout, headers=headers)

    def smartrecruiters_postings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-smartrecruiters-postings', params, response_type=response_type, timeout=timeout, headers=headers)

    def teamtailor_jobs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-teamtailor-jobs', params, response_type=response_type, timeout=timeout, headers=headers)

    def ukg_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-ukg-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def workable_posting(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-workable-posting', params, response_type=response_type, timeout=timeout, headers=headers)

    def workable_postings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-workable-postings', params, response_type=response_type, timeout=timeout, headers=headers)

    def workday_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-workday-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def workday_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobs-workday-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobtech_ad(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobtech-ad', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobtech_complete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobtech-complete', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobtech_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobtech-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobtech_taxonomy_autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobtech-taxonomy-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobtech_taxonomy_concepts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobtech-taxonomy-concepts', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobtech_taxonomy_types(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobtech-taxonomy-types', params, response_type=response_type, timeout=timeout, headers=headers)

    def jobtech_taxonomy_versions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('jobtech-taxonomy-versions', params, response_type=response_type, timeout=timeout, headers=headers)

    def karirhub_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('karirhub-codes', params, response_type=response_type, timeout=timeout, headers=headers)

    def karirhub_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('karirhub-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def karirhub_skills(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('karirhub-skills', params, response_type=response_type, timeout=timeout, headers=headers)

    def karirhub_vacancy(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('karirhub-vacancy', params, response_type=response_type, timeout=timeout, headers=headers)

    def meta_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('meta-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def meta_jobs_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('meta-jobs-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def meta_jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('meta-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def mpsv_codelists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mpsv-codelists', params, response_type=response_type, timeout=timeout, headers=headers)

    def mpsv_districts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mpsv-districts', params, response_type=response_type, timeout=timeout, headers=headers)

    def mpsv_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mpsv-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def mpsv_municipalities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mpsv-municipalities', params, response_type=response_type, timeout=timeout, headers=headers)

    def mpsv_regions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mpsv-regions', params, response_type=response_type, timeout=timeout, headers=headers)

    def mpsv_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mpsv-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def mycareersfuture_companies_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mycareersfuture-companies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def mycareersfuture_company(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mycareersfuture-company', params, response_type=response_type, timeout=timeout, headers=headers)

    def mycareersfuture_company_jobs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mycareersfuture-company-jobs', params, response_type=response_type, timeout=timeout, headers=headers)

    def mycareersfuture_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mycareersfuture-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def mycareersfuture_job_titles_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mycareersfuture-job-titles-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def mycareersfuture_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mycareersfuture-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def mycareersfuture_search_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mycareersfuture-search-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def mycareersfuture_skills_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mycareersfuture-skills-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def mymsd_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mymsd-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def mymsd_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mymsd-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def mymsd_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mymsd-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    def mymsd_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mymsd-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def ncs_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ncs-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def ncs_functional_areas(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ncs-functional-areas', params, response_type=response_type, timeout=timeout, headers=headers)

    def ncs_international(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ncs-international', params, response_type=response_type, timeout=timeout, headers=headers)

    def ncs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ncs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def ncs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ncs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def ncs_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ncs-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def neaims_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('neaims-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def neaims_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('neaims-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def neaims_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('neaims-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def neaims_similar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('neaims-similar', params, response_type=response_type, timeout=timeout, headers=headers)

    def taiwanjobs_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('taiwanjobs-codes', params, response_type=response_type, timeout=timeout, headers=headers)

    def taiwanjobs_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('taiwanjobs-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def taiwanjobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('taiwanjobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def taiwanjobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('taiwanjobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def tesla_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tesla-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def tesla_jobs_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tesla-jobs-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def tyomarkkinatori_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tyomarkkinatori-codes', params, response_type=response_type, timeout=timeout, headers=headers)

    def tyomarkkinatori_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tyomarkkinatori-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def tyomarkkinatori_occupations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tyomarkkinatori-occupations', params, response_type=response_type, timeout=timeout, headers=headers)

    def tyomarkkinatori_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('tyomarkkinatori-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def usajobs_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('usajobs-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def usajobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('usajobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def usajobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('usajobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def usajobs_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('usajobs-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def work24_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('work24-codes', params, response_type=response_type, timeout=timeout, headers=headers)

    def work24_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('work24-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def work24_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('work24-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def work24_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('work24-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def workforceaustralia_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('workforceaustralia-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def workforceaustralia_in_demand(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('workforceaustralia-in-demand', params, response_type=response_type, timeout=timeout, headers=headers)

    def workforceaustralia_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('workforceaustralia-job', params, response_type=response_type, timeout=timeout, headers=headers)

    def workforceaustralia_occupations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('workforceaustralia-occupations', params, response_type=response_type, timeout=timeout, headers=headers)

    def workforceaustralia_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('workforceaustralia-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def workforceaustralia_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('workforceaustralia-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncJobsClient(AsyncCrawloraClient):
    """Asynchronous Jobs API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-jobs-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def amazon_jobs_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('amazon-jobs-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def amazon_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('amazon-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def amazon_jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('amazon-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_jobs_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-jobs-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def apple_jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeidsplassen_ad(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeidsplassen-ad', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeidsplassen_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeidsplassen-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeidsplassen_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeidsplassen-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeidsplassen_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeidsplassen-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeitsagentur_employer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeitsagentur-employer', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeitsagentur_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeitsagentur-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeitsagentur_internships(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeitsagentur-internships', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeitsagentur_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeitsagentur-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeitsagentur_jobs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeitsagentur-jobs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeitsagentur_occupations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeitsagentur-occupations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeitsagentur_places(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeitsagentur-places', params, response_type=response_type, timeout=timeout, headers=headers)

    async def arbeitsagentur_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('arbeitsagentur-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def buscadordeempleo_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('buscadordeempleo-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def buscadordeempleo_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('buscadordeempleo-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def buscadordeempleo_vacancy(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('buscadordeempleo-vacancy', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dpsa_circular(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dpsa-circular', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dpsa_circulars(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dpsa-circulars', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dpsa_post(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dpsa-post', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dpsa_posts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dpsa-posts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def eures_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eures-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def eures_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eures-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def eures_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eures-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def eures_occupations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eures-occupations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def eures_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eures-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def eures_skills(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eures-skills', params, response_type=response_type, timeout=timeout, headers=headers)

    async def eures_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('eures-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def findajob_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('findajob-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def findajob_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('findajob-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def findajob_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('findajob-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def findajob_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('findajob-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def google_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('google-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def google_jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('google-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hellowork_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hellowork-codes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hellowork_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hellowork-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hellowork_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hellowork-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hellowork_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hellowork-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hkies_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hkies-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hkies_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hkies-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hkies_job_titles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hkies-job-titles', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hkies_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hkies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ibm_jobs_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ibm-jobs-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ibm_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ibm-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ibm_jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ibm-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def indeed_countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('indeed-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    async def indeed_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('indeed-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def indeed_locations_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('indeed-locations-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def indeed_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('indeed-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def iskur_districts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('iskur-districts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def iskur_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('iskur-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def iskur_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('iskur-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def iskur_occupations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('iskur-occupations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def iskur_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('iskur-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobbank_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobbank-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobbank_job_titles_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobbank-job-titles-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobbank_job_how_to_apply(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobbank-job-how-to-apply', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobbank_locations_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobbank-locations-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobbank_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobbank-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobbank_search_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobbank-search-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobroom_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobroom-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobroom_localities_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobroom-localities-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobroom_occupation_labels(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobroom-occupation-labels', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobroom_occupations_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobroom-occupations-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobroom_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobroom-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobroom_search_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobroom-search-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ashby_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-ashby-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def company_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-company-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def eightfold_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-eightfold-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def eightfold_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-eightfold-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gem_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-gem-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def greenhouse_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-greenhouse-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def greenhouse_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-greenhouse-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gupy_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-gupy-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def gupy_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-gupy-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hiring_signals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-hiring-signals', params, response_type=response_type, timeout=timeout, headers=headers)

    async def icims_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-icims-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def icims_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-icims-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def lever_posting(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-lever-posting', params, response_type=response_type, timeout=timeout, headers=headers)

    async def lever_postings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-lever-postings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def oracle_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-oracle-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def oracle_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-oracle-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def personio_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-personio-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def phenom_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-phenom-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def phenom_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-phenom-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pinpoint_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-pinpoint-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def recruitee_offer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-recruitee-offer', params, response_type=response_type, timeout=timeout, headers=headers)

    async def recruitee_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-recruitee-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def rippling_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-rippling-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def rippling_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-rippling-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def smartrecruiters_posting(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-smartrecruiters-posting', params, response_type=response_type, timeout=timeout, headers=headers)

    async def smartrecruiters_postings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-smartrecruiters-postings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def teamtailor_jobs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-teamtailor-jobs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ukg_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-ukg-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def workable_posting(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-workable-posting', params, response_type=response_type, timeout=timeout, headers=headers)

    async def workable_postings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-workable-postings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def workday_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-workday-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def workday_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobs-workday-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobtech_ad(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobtech-ad', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobtech_complete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobtech-complete', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobtech_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobtech-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobtech_taxonomy_autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobtech-taxonomy-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobtech_taxonomy_concepts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobtech-taxonomy-concepts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobtech_taxonomy_types(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobtech-taxonomy-types', params, response_type=response_type, timeout=timeout, headers=headers)

    async def jobtech_taxonomy_versions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('jobtech-taxonomy-versions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def karirhub_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('karirhub-codes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def karirhub_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('karirhub-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def karirhub_skills(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('karirhub-skills', params, response_type=response_type, timeout=timeout, headers=headers)

    async def karirhub_vacancy(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('karirhub-vacancy', params, response_type=response_type, timeout=timeout, headers=headers)

    async def meta_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('meta-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def meta_jobs_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('meta-jobs-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def meta_jobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('meta-jobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mpsv_codelists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mpsv-codelists', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mpsv_districts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mpsv-districts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mpsv_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mpsv-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mpsv_municipalities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mpsv-municipalities', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mpsv_regions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mpsv-regions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mpsv_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mpsv-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mycareersfuture_companies_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mycareersfuture-companies-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mycareersfuture_company(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mycareersfuture-company', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mycareersfuture_company_jobs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mycareersfuture-company-jobs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mycareersfuture_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mycareersfuture-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mycareersfuture_job_titles_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mycareersfuture-job-titles-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mycareersfuture_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mycareersfuture-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mycareersfuture_search_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mycareersfuture-search-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mycareersfuture_skills_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mycareersfuture-skills-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mymsd_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mymsd-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mymsd_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mymsd-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mymsd_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mymsd-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mymsd_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mymsd-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ncs_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ncs-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ncs_functional_areas(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ncs-functional-areas', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ncs_international(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ncs-international', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ncs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ncs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ncs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ncs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ncs_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ncs-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def neaims_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('neaims-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def neaims_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('neaims-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def neaims_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('neaims-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def neaims_similar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('neaims-similar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def taiwanjobs_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('taiwanjobs-codes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def taiwanjobs_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('taiwanjobs-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def taiwanjobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('taiwanjobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def taiwanjobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('taiwanjobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tesla_jobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tesla-jobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tesla_jobs_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tesla-jobs-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tyomarkkinatori_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tyomarkkinatori-codes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tyomarkkinatori_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tyomarkkinatori-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tyomarkkinatori_occupations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tyomarkkinatori-occupations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tyomarkkinatori_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('tyomarkkinatori-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def usajobs_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('usajobs-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def usajobs_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('usajobs-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def usajobs_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('usajobs-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def usajobs_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('usajobs-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def work24_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('work24-codes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def work24_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('work24-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def work24_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('work24-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def work24_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('work24-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def workforceaustralia_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('workforceaustralia-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def workforceaustralia_in_demand(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('workforceaustralia-in-demand', params, response_type=response_type, timeout=timeout, headers=headers)

    async def workforceaustralia_job(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('workforceaustralia-job', params, response_type=response_type, timeout=timeout, headers=headers)

    async def workforceaustralia_occupations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('workforceaustralia-occupations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def workforceaustralia_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('workforceaustralia-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def workforceaustralia_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('workforceaustralia-suggest', params, response_type=response_type, timeout=timeout, headers=headers)
