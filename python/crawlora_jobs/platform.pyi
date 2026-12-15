from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelWorkforceaustraliaSuggestResponseDoc = TypedDict('ModelWorkforceaustraliaSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWorkforceaustraliaSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWorkforceaustraliaSuggestResponse = TypedDict('ModelWorkforceaustraliaSuggestResponse', {
    'q': NotRequired[str],
    'suggestions': NotRequired[list[str]],
}, total=False)

ModelWorkforceaustraliaSearchResponseDoc = TypedDict('ModelWorkforceaustraliaSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWorkforceaustraliaSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWorkforceaustraliaSearchResponse = TypedDict('ModelWorkforceaustraliaSearchResponse', {
    'max_page': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'results': NotRequired[list[ModelWorkforceaustraliaSearchResult]],
    'sort': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelWorkforceaustraliaSearchResult = TypedDict('ModelWorkforceaustraliaSearchResult', {
    'score': NotRequired[float],
    'vacancy': NotRequired[ModelWorkforceaustraliaVacancy],
}, total=False)

ModelWorkforceaustraliaVacancy = TypedDict('ModelWorkforceaustraliaVacancy', {
    'address_line1': NotRequired[str],
    'address_line2': NotRequired[str],
    'address_line3': NotRequired[str],
    'anticipated_to_start': NotRequired[Any],
    'anticipated_vacancy_flag': NotRequired[bool],
    'application_questions': NotRequired[list[str]],
    'closed_date': NotRequired[Any],
    'contact_address_line1': NotRequired[str],
    'contact_email': NotRequired[str],
    'contact_fax': NotRequired[str],
    'contact_name': NotRequired[str],
    'contact_number': NotRequired[str],
    'contact_post_code': NotRequired[str],
    'contact_suburb': NotRequired[str],
    'contract_type': NotRequired[Any],
    'creation_date': NotRequired[str],
    'days_old': NotRequired[int],
    'description': NotRequired[str],
    'display_from_date': NotRequired[str],
    'employer_id': NotRequired[str],
    'employer_name': NotRequired[str],
    'expected_start_date': NotRequired[Any],
    'expiry_date': NotRequired[str],
    'has_applied': NotRequired[bool],
    'how_to_apply_code': NotRequired[str],
    'industry': NotRequired[ModelWorkforceaustraliaCodeLabel],
    'is_apply_online_job': NotRequired[bool],
    'is_external_job': NotRequired[bool],
    'is_favourite': NotRequired[bool],
    'is_indigenous_job': NotRequired[bool],
    'is_new_job': NotRequired[bool],
    'job_duration': NotRequired[Any],
    'job_hours_description': NotRequired[str],
    'job_type': NotRequired[ModelWorkforceaustraliaCodeLabel],
    'latitude': NotRequired[str],
    'location': NotRequired[ModelWorkforceaustraliaCodeLabel],
    'logo_url': NotRequired[str],
    'longitude': NotRequired[str],
    'modified_date': NotRequired[str],
    'occupation': NotRequired[ModelWorkforceaustraliaCodeLabel],
    'organisation': NotRequired[ModelWorkforceaustraliaCodeLabel],
    'positions_available': NotRequired[int],
    'post_code': NotRequired[str],
    'salary': NotRequired[ModelWorkforceaustraliaCodeLabel],
    'site': NotRequired[ModelWorkforceaustraliaCodeLabel],
    'source': NotRequired[str],
    'state': NotRequired[str],
    'suburb': NotRequired[str],
    'tenure': NotRequired[ModelWorkforceaustraliaCodeLabel],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'vacancy_id': NotRequired[int],
    'view_count': NotRequired[int],
    'website_url': NotRequired[str],
    'work_type': NotRequired[ModelWorkforceaustraliaCodeLabel],
}, total=False)

ModelWorkforceaustraliaCodeLabel = TypedDict('ModelWorkforceaustraliaCodeLabel', {
    'code': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelWorkforceaustraliaOccupationsResponseDoc = TypedDict('ModelWorkforceaustraliaOccupationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWorkforceaustraliaOccupationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWorkforceaustraliaOccupationsResponse = TypedDict('ModelWorkforceaustraliaOccupationsResponse', {
    'industry_code': NotRequired[str],
    'occupations': NotRequired[list[ModelWorkforceaustraliaCodeLabel]],
}, total=False)

ModelWorkforceaustraliaJobResponseDoc = TypedDict('ModelWorkforceaustraliaJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWorkforceaustraliaVacancy],
    'msg': NotRequired[str],
}, total=False)

ModelWorkforceaustraliaInDemandResponseDoc = TypedDict('ModelWorkforceaustraliaInDemandResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWorkforceaustraliaInDemandResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWorkforceaustraliaInDemandResponse = TypedDict('ModelWorkforceaustraliaInDemandResponse', {
    'searches': NotRequired[list[ModelWorkforceaustraliaInDemandSearch]],
}, total=False)

ModelWorkforceaustraliaInDemandSearch = TypedDict('ModelWorkforceaustraliaInDemandSearch', {
    'industry': NotRequired[ModelWorkforceaustraliaCodeLabel],
    'locations': NotRequired[list[ModelWorkforceaustraliaCodeLabel]],
    'occupations': NotRequired[list[ModelWorkforceaustraliaCodeLabel]],
    'search_text': NotRequired[str],
}, total=False)

ModelWorkforceaustraliaFiltersResponseDoc = TypedDict('ModelWorkforceaustraliaFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWorkforceaustraliaFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWorkforceaustraliaFiltersResponse = TypedDict('ModelWorkforceaustraliaFiltersResponse', {
    'contract_types': NotRequired[list[ModelWorkforceaustraliaCodeLabel]],
    'industries': NotRequired[list[ModelWorkforceaustraliaIndustry]],
    'job_ages': NotRequired[list[ModelWorkforceaustraliaCodeLabel]],
    'locations': NotRequired[list[ModelWorkforceaustraliaLocation]],
    'salaries': NotRequired[list[ModelWorkforceaustraliaCodeLabel]],
    'sorts': NotRequired[list[ModelWorkforceaustraliaSortOption]],
    'special_vacancy_types': NotRequired[list[ModelWorkforceaustraliaCodeLabel]],
    'statistics': NotRequired[ModelWorkforceaustraliaStatistics],
    'tenures': NotRequired[list[ModelWorkforceaustraliaCodeLabel]],
    'work_types': NotRequired[list[ModelWorkforceaustraliaCodeLabel]],
}, total=False)

ModelWorkforceaustraliaStatistics = TypedDict('ModelWorkforceaustraliaStatistics', {
    'facets': NotRequired[dict[str, list[ModelWorkforceaustraliaFacetValue]]],
    'total_count': NotRequired[int],
}, total=False)

ModelWorkforceaustraliaFacetValue = TypedDict('ModelWorkforceaustraliaFacetValue', {
    'count': NotRequired[int],
    'value': NotRequired[str],
}, total=False)

ModelWorkforceaustraliaSortOption = TypedDict('ModelWorkforceaustraliaSortOption', {
    'label': NotRequired[str],
    'upstream': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelWorkforceaustraliaLocation = TypedDict('ModelWorkforceaustraliaLocation', {
    'code': NotRequired[str],
    'label': NotRequired[str],
    'state_code': NotRequired[str],
    'state_label': NotRequired[str],
}, total=False)

ModelWorkforceaustraliaIndustry = TypedDict('ModelWorkforceaustraliaIndustry', {
    'code': NotRequired[str],
    'label': NotRequired[str],
    'occupations': NotRequired[list[ModelWorkforceaustraliaCodeLabel]],
}, total=False)

ModelWork24SearchResponseDoc = TypedDict('ModelWork24SearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWork24SearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWork24SearchResponse = TypedDict('ModelWork24SearchResponse', {
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'results': NotRequired[list[ModelWork24JobSummary]],
    'sort': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelWork24JobSummary = TypedDict('ModelWork24JobSummary', {
    'career': NotRequired[str],
    'company': NotRequired[str],
    'company_id': NotRequired[str],
    'company_labels': NotRequired[list[str]],
    'deadline': NotRequired[str],
    'deadline_text': NotRequired[str],
    'education': NotRequired[str],
    'id': NotRequired[str],
    'info_group': NotRequired[str],
    'info_type': NotRequired[str],
    'location': NotRequired[str],
    'online_apply': NotRequired[bool],
    'pay': NotRequired[str],
    'posted_date': NotRequired[str],
    'source': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'work_terms': NotRequired[list[str]],
}, total=False)

ModelWork24JobResponseDoc = TypedDict('ModelWork24JobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWork24Job],
    'msg': NotRequired[str],
}, total=False)

ModelWork24Job = TypedDict('ModelWork24Job', {
    'attachments': NotRequired[list[str]],
    'company': NotRequired[str],
    'company_id': NotRequired[str],
    'contact_fax': NotRequired[str],
    'contact_name': NotRequired[str],
    'contact_phone': NotRequired[str],
    'contacts': NotRequired[list[ModelWork24Contact]],
    'customer_no': NotRequired[str],
    'deadline': NotRequired[str],
    'employment_type': NotRequired[str],
    'fields': NotRequired[list[ModelWork24Field]],
    'id': NotRequired[str],
    'info_group': NotRequired[str],
    'info_type': NotRequired[str],
    'job_description': NotRequired[str],
    'map_x': NotRequired[str],
    'map_y': NotRequired[str],
    'pay': NotRequired[str],
    'source': NotRequired[str],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'views': NotRequired[int],
    'work_place': NotRequired[str],
}, total=False)

ModelWork24Field = TypedDict('ModelWork24Field', {
    'label': NotRequired[str],
    'section': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelWork24Contact = TypedDict('ModelWork24Contact', {
    'fax': NotRequired[str],
    'name': NotRequired[str],
    'phone': NotRequired[str],
}, total=False)

ModelWork24FiltersResponseDoc = TypedDict('ModelWork24FiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWork24FiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWork24FiltersResponse = TypedDict('ModelWork24FiltersResponse', {
    'code_types': NotRequired[list[str]],
    'languages': NotRequired[list[ModelWork24FilterValue]],
    'page_sizes': NotRequired[list[int]],
    'params': NotRequired[list[ModelWork24FilterParam]],
    'regions': NotRequired[list[ModelWork24FilterValue]],
    'sources': NotRequired[list[ModelWork24FilterValue]],
}, total=False)

ModelWork24FilterValue = TypedDict('ModelWork24FilterValue', {
    'code': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelWork24FilterParam = TypedDict('ModelWork24FilterParam', {
    'form_field': NotRequired[str],
    'param': NotRequired[str],
    'values': NotRequired[list[ModelWork24FilterValue]],
}, total=False)

ModelWork24CodesResponseDoc = TypedDict('ModelWork24CodesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWork24CodesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWork24CodesResponse = TypedDict('ModelWork24CodesResponse', {
    'codes': NotRequired[list[ModelWork24Code]],
    'parent': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelWork24Code = TypedDict('ModelWork24Code', {
    'active': NotRequired[bool],
    'code': NotRequired[str],
    'label': NotRequired[str],
    'parent': NotRequired[str],
    'search_param': NotRequired[str],
    'selectable': NotRequired[bool],
    'x': NotRequired[str],
    'y': NotRequired[str],
}, total=False)

ModelUsajobsSuggestResponseDoc = TypedDict('ModelUsajobsSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelUsajobsSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelUsajobsSuggestResponse = TypedDict('ModelUsajobsSuggestResponse', {
    'popular': NotRequired[bool],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'suggestions': NotRequired[list[ModelUsajobsSuggestion]],
    'type': NotRequired[str],
}, total=False)

ModelUsajobsSuggestion = TypedDict('ModelUsajobsSuggestion', {
    'acronym': NotRequired[str],
    'code': NotRequired[str],
    'code_text': NotRequired[str],
    'end_date': NotRequired[str],
    'kind': NotRequired[str],
    'name': NotRequired[str],
    'ranking': NotRequired[int],
    'start_date': NotRequired[str],
    'sub_term': NotRequired[str],
    'tier': NotRequired[int],
}, total=False)

ModelUsajobsSearchResponseDoc = TypedDict('ModelUsajobsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelUsajobsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelUsajobsSearchResponse = TypedDict('ModelUsajobsSearchResponse', {
    'facets': NotRequired[dict[str, list[ModelUsajobsFacetCount]]],
    'is_radial_search': NotRequired[bool],
    'jobs': NotRequired[list[ModelUsajobsJob]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'query': NotRequired[str],
    'search_id': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'suggestions': NotRequired[list[str]],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelUsajobsJob = TypedDict('ModelUsajobsJob', {
    'agency': NotRequired[str],
    'announcement_number': NotRequired[str],
    'appointment_type': NotRequired[str],
    'close_date': NotRequired[str],
    'closing_notice': NotRequired[str],
    'closing_type': NotRequired[str],
    'closing_type_option': NotRequired[str],
    'date_display': NotRequired[str],
    'department': NotRequired[str],
    'high_grade': NotRequired[str],
    'hiring_paths': NotRequired[list[ModelUsajobsHiringPath]],
    'id': NotRequired[str],
    'location': NotRequired[str],
    'location_count': NotRequired[int],
    'location_display': NotRequired[str],
    'location_name': NotRequired[str],
    'low_grade': NotRequired[str],
    'minimum_salary': NotRequired[float],
    'open_date': NotRequired[str],
    'pay_plan': NotRequired[str],
    'relocation': NotRequired[bool],
    'salary_display': NotRequired[str],
    'series': NotRequired[list[ModelUsajobsSeriesRef]],
    'sub_agency': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'work_schedule': NotRequired[str],
}, total=False)

ModelUsajobsSeriesRef = TypedDict('ModelUsajobsSeriesRef', {
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelUsajobsHiringPath = TypedDict('ModelUsajobsHiringPath', {
    'code': NotRequired[str],
    'label': NotRequired[str],
    'tooltip': NotRequired[str],
}, total=False)

ModelUsajobsFacetCount = TypedDict('ModelUsajobsFacetCount', {
    'count': NotRequired[int],
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelUsajobsJobResponseDoc = TypedDict('ModelUsajobsJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelUsajobsJobDetail],
    'msg': NotRequired[str],
}, total=False)

ModelUsajobsJobDetail = TypedDict('ModelUsajobsJobDetail', {
    'additional_information': NotRequired[str],
    'agency': NotRequired[str],
    'agency_contact': NotRequired[ModelUsajobsAgencyContact],
    'agency_description': NotRequired[str],
    'announcement_number': NotRequired[str],
    'apply_url': NotRequired[str],
    'appointment_type': NotRequired[str],
    'background_checks': NotRequired[list[str]],
    'base_salary': NotRequired[ModelUsajobsBaseSalary],
    'benefits': NotRequired[str],
    'benefits_url': NotRequired[str],
    'closing_notice': NotRequired[str],
    'conditions_of_employment': NotRequired[str],
    'control_number': NotRequired[str],
    'date_display': NotRequired[str],
    'date_posted': NotRequired[str],
    'department': NotRequired[str],
    'drug_test': NotRequired[str],
    'duties': NotRequired[str],
    'education': NotRequired[str],
    'employment_type': NotRequired[str],
    'evaluation': NotRequired[str],
    'fair_and_transparent': NotRequired[str],
    'federal_service_type': NotRequired[str],
    'financial_disclosure': NotRequired[str],
    'hiring_office': NotRequired[str],
    'hiring_organization': NotRequired[str],
    'hiring_path_clarification': NotRequired[str],
    'hiring_paths': NotRequired[list[ModelUsajobsHiringPathDetail]],
    'how_to_apply': NotRequired[str],
    'id': NotRequired[str],
    'job_locations': NotRequired[list[ModelUsajobsJobLocation]],
    'locations': NotRequired[list[str]],
    'next_steps': NotRequired[str],
    'overview': NotRequired[list[ModelUsajobsLabelValue]],
    'pay_plan': NotRequired[str],
    'pay_scale_grade': NotRequired[str],
    'position_sensitivity': NotRequired[str],
    'promotion_potential': NotRequired[str],
    'qualifications': NotRequired[str],
    'relocation_reimbursed': NotRequired[str],
    'remote_job': NotRequired[str],
    'required_documents': NotRequired[str],
    'salary': NotRequired[str],
    'security_clearance': NotRequired[str],
    'series': NotRequired[list[ModelUsajobsSeriesRef]],
    'status': NotRequired[str],
    'summary': NotRequired[str],
    'supervisory_status': NotRequired[str],
    'telework_eligible': NotRequired[str],
    'title': NotRequired[str],
    'travel_required': NotRequired[str],
    'union': NotRequired[str],
    'url': NotRequired[str],
    'vacancies': NotRequired[str],
    'valid_through': NotRequired[str],
    'videos': NotRequired[list[str]],
    'work_schedule': NotRequired[str],
}, total=False)

ModelUsajobsLabelValue = TypedDict('ModelUsajobsLabelValue', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelUsajobsJobLocation = TypedDict('ModelUsajobsJobLocation', {
    'country': NotRequired[str],
    'locality': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

ModelUsajobsHiringPathDetail = TypedDict('ModelUsajobsHiringPathDetail', {
    'description': NotRequired[str],
    'label': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelUsajobsBaseSalary = TypedDict('ModelUsajobsBaseSalary', {
    'currency': NotRequired[str],
    'max_value': NotRequired[float],
    'min_value': NotRequired[float],
    'unit': NotRequired[str],
    'value': NotRequired[float],
}, total=False)

ModelUsajobsAgencyContact = TypedDict('ModelUsajobsAgencyContact', {
    'address': NotRequired[list[str]],
    'email': NotRequired[str],
    'fax': NotRequired[str],
    'fields': NotRequired[list[ModelUsajobsLabelValue]],
    'name': NotRequired[str],
    'phone': NotRequired[str],
    'website': NotRequired[str],
}, total=False)

ModelUsajobsFiltersResponseDoc = TypedDict('ModelUsajobsFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelUsajobsFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelUsajobsFiltersResponse = TypedDict('ModelUsajobsFiltersResponse', {
    'agencies': NotRequired[list[ModelUsajobsOrganization]],
    'appointment_types': NotRequired[list[ModelUsajobsOption]],
    'departments': NotRequired[list[ModelUsajobsOrganization]],
    'grades': NotRequired[list[ModelUsajobsOption]],
    'hiring_paths': NotRequired[list[ModelUsajobsOption]],
    'radius': NotRequired[list[ModelUsajobsOption]],
    'security_clearances': NotRequired[list[ModelUsajobsOption]],
    'series_families': NotRequired[list[ModelUsajobsSeriesFamily]],
    'sort': NotRequired[list[ModelUsajobsOption]],
    'source_url': NotRequired[str],
    'travel': NotRequired[list[ModelUsajobsOption]],
    'work_schedules': NotRequired[list[ModelUsajobsOption]],
}, total=False)

ModelUsajobsOption = TypedDict('ModelUsajobsOption', {
    'group': NotRequired[str],
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelUsajobsSeriesFamily = TypedDict('ModelUsajobsSeriesFamily', {
    'code': NotRequired[str],
    'name': NotRequired[str],
    'series': NotRequired[list[ModelUsajobsSeriesRef]],
}, total=False)

ModelUsajobsOrganization = TypedDict('ModelUsajobsOrganization', {
    'acronym': NotRequired[str],
    'code': NotRequired[str],
    'name': NotRequired[str],
    'parent': NotRequired[str],
}, total=False)

ModelTyomarkkinatoriSearchResponseDoc = TypedDict('ModelTyomarkkinatoriSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTyomarkkinatoriSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTyomarkkinatoriSearchResponse = TypedDict('ModelTyomarkkinatoriSearchResponse', {
    'has_more': NotRequired[bool],
    'jobs': NotRequired[list[dict[str, Any]]],
    'last_page': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelTyomarkkinatoriOccupationsResponseDoc = TypedDict('ModelTyomarkkinatoriOccupationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTyomarkkinatoriOccupationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTyomarkkinatoriOccupationsResponse = TypedDict('ModelTyomarkkinatoriOccupationsResponse', {
    'count': NotRequired[int],
    'tree': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelTyomarkkinatoriJobResponseDoc = TypedDict('ModelTyomarkkinatoriJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelTyomarkkinatoriCodesResponseDoc = TypedDict('ModelTyomarkkinatoriCodesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTyomarkkinatoriCodesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTyomarkkinatoriCodesResponse = TypedDict('ModelTyomarkkinatoriCodesResponse', {
    'codes': NotRequired[list[ModelTyomarkkinatoriCode]],
    'codeset': NotRequired[str],
    'count': NotRequired[int],
    'upstream_codeset': NotRequired[str],
}, total=False)

ModelTyomarkkinatoriCode = TypedDict('ModelTyomarkkinatoriCode', {
    'code': NotRequired[str],
    'end_date': NotRequired[str],
    'extensions': NotRequired[list[ModelTyomarkkinatoriCodeExtension]],
    'labels': NotRequired[dict[str, str]],
    'modified': NotRequired[str],
    'parent': NotRequired[str],
    'start_date': NotRequired[str],
}, total=False)

ModelTyomarkkinatoriCodeExtension = TypedDict('ModelTyomarkkinatoriCodeExtension', {
    'end_date': NotRequired[str],
    'modified': NotRequired[str],
    'start_date': NotRequired[str],
    'type': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelTeslajobsListResponseDoc = TypedDict('ModelTeslajobsListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTeslajobsListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTeslajobsListResponse = TypedDict('ModelTeslajobsListResponse', {
    'jobs': NotRequired[list[ModelTeslajobsTeslaJobListing]],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'query': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelTeslajobsTeslaJobListing = TypedDict('ModelTeslajobsTeslaJobListing', {
    'department': NotRequired[str],
    'id': NotRequired[str],
    'location': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelTeslajobsJobResponseDoc = TypedDict('ModelTeslajobsJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTeslajobsTeslaJob],
    'msg': NotRequired[str],
}, total=False)

ModelTeslajobsTeslaJob = TypedDict('ModelTeslajobsTeslaJob', {
    'apply_url': NotRequired[str],
    'compensation_text': NotRequired[str],
    'country': NotRequired[str],
    'department': NotRequired[str],
    'description': NotRequired[str],
    'employment_type': NotRequired[str],
    'id': NotRequired[str],
    'job_family': NotRequired[str],
    'location': NotRequired[str],
    'requirements': NotRequired[str],
    'responsibilities': NotRequired[str],
    'state': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTaiwanjobsSearchResponseDoc = TypedDict('ModelTaiwanjobsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTaiwanjobsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTaiwanjobsSearchResponse = TypedDict('ModelTaiwanjobsSearchResponse', {
    'capped': NotRequired[bool],
    'count': NotRequired[int],
    'individual_hint': NotRequired[dict[str, Any]],
    'jobs': NotRequired[list[dict[str, Any]]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'source': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelTaiwanjobsJobResponseDoc = TypedDict('ModelTaiwanjobsJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTaiwanjobsJobResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTaiwanjobsJobResponse = TypedDict('ModelTaiwanjobsJobResponse', {
    'company': NotRequired[str],
    'company_url': NotRequired[str],
    'district_code': NotRequired[str],
    'employer_id': NotRequired[str],
    'hire_id': NotRequired[str],
    'occupation': NotRequired[str],
    'occupation_code': NotRequired[str],
    'sections': NotRequired[list[ModelTaiwanjobsSection]],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTaiwanjobsSection = TypedDict('ModelTaiwanjobsSection', {
    'fields': NotRequired[list[ModelTaiwanjobsField]],
    'heading': NotRequired[str],
}, total=False)

ModelTaiwanjobsField = TypedDict('ModelTaiwanjobsField', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelTaiwanjobsFiltersResponseDoc = TypedDict('ModelTaiwanjobsFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTaiwanjobsFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTaiwanjobsFiltersResponse = TypedDict('ModelTaiwanjobsFiltersResponse', {
    'max_page_size': NotRequired[int],
    'params': NotRequired[list[ModelTaiwanjobsFilterParam]],
    'result_cap': NotRequired[int],
}, total=False)

ModelTaiwanjobsFilterParam = TypedDict('ModelTaiwanjobsFilterParam', {
    'field': NotRequired[str],
    'multiple': NotRequired[bool],
    'note': NotRequired[str],
    'param': NotRequired[str],
    'source': NotRequired[str],
    'values': NotRequired[list[ModelTaiwanjobsChoice]],
}, total=False)

ModelTaiwanjobsChoice = TypedDict('ModelTaiwanjobsChoice', {
    'code': NotRequired[str],
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelTaiwanjobsCodesResponseDoc = TypedDict('ModelTaiwanjobsCodesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTaiwanjobsCodesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTaiwanjobsCodesResponse = TypedDict('ModelTaiwanjobsCodesResponse', {
    'count': NotRequired[int],
    'groups': NotRequired[list[ModelTaiwanjobsCodeGroup]],
    'param': NotRequired[str],
    'source': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelTaiwanjobsCodeGroup = TypedDict('ModelTaiwanjobsCodeGroup', {
    'children': NotRequired[list[ModelTaiwanjobsCodeEntry]],
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelTaiwanjobsCodeEntry = TypedDict('ModelTaiwanjobsCodeEntry', {
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelNeaimsSimilarResponseDoc = TypedDict('ModelNeaimsSimilarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNeaimsSimilarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNeaimsSimilarResponse = TypedDict('ModelNeaimsSimilarResponse', {
    'count': NotRequired[int],
    'id': NotRequired[str],
    'jobs': NotRequired[list[ModelNeaimsJob]],
}, total=False)

ModelNeaimsJob = TypedDict('ModelNeaimsJob', {
    'address': NotRequired[str],
    'advert_end_date': NotRequired[str],
    'advert_start_date': NotRequired[str],
    'advert_status': NotRequired[str],
    'cancel_reason': NotRequired[str],
    'city': NotRequired[str],
    'client_id': NotRequired[str],
    'client_name': NotRequired[str],
    'country': NotRequired[str],
    'created_date': NotRequired[str],
    'currency': NotRequired[str],
    'currency_id': NotRequired[str],
    'demand_letter_id': NotRequired[str],
    'demand_letter_ref': NotRequired[str],
    'description_html': NotRequired[str],
    'description_text': NotRequired[str],
    'duration': NotRequired[str],
    'experience_level': NotRequired[str],
    'experience_level_id': NotRequired[str],
    'experience_required': NotRequired[str],
    'gender': NotRequired[str],
    'gender_id': NotRequired[str],
    'gross_pay': NotRequired[float],
    'id': NotRequired[str],
    'industry_id': NotRequired[str],
    'industry_name': NotRequired[str],
    'institution_id': NotRequired[str],
    'institution_logo': NotRequired[str],
    'institution_name': NotRequired[str],
    'is_featured': NotRequired[bool],
    'is_local': NotRequired[bool],
    'is_readvertised': NotRequired[bool],
    'job_type': NotRequired[str],
    'job_type_id': NotRequired[str],
    'max_salary': NotRequired[float],
    'min_salary': NotRequired[float],
    'occupation': NotRequired[str],
    'occupation_id': NotRequired[str],
    'payment_frequency': NotRequired[str],
    'payment_frequency_id': NotRequired[str],
    'post_status': NotRequired[str],
    'qualification_id': NotRequired[str],
    'qualification_name': NotRequired[str],
    'recruitment_steps': NotRequired[list[dict[str, Any]]],
    'reference_no': NotRequired[str],
    'requirements_html': NotRequired[str],
    'requirements_text': NotRequired[str],
    'responsibilities_html': NotRequired[str],
    'responsibilities_text': NotRequired[str],
    'salary_confidential': NotRequired[bool],
    'skills': NotRequired[list[ModelNeaimsSkill]],
    'start_period': NotRequired[str],
    'start_period_id': NotRequired[str],
    'status': NotRequired[str],
    'study_area': NotRequired[str],
    'study_area_id': NotRequired[str],
    'summary_html': NotRequired[str],
    'summary_text': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'vacancy_count': NotRequired[int],
    'work_style': NotRequired[str],
    'work_style_id': NotRequired[str],
    'working_hours': NotRequired[str],
}, total=False)

ModelNeaimsSkill = TypedDict('ModelNeaimsSkill', {
    'global_skill_id': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelNeaimsSearchResponseDoc = TypedDict('ModelNeaimsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNeaimsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNeaimsSearchResponse = TypedDict('ModelNeaimsSearchResponse', {
    'count': NotRequired[int],
    'jobs': NotRequired[list[ModelNeaimsJob]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelNeaimsJobResponseDoc = TypedDict('ModelNeaimsJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNeaimsJob],
    'msg': NotRequired[str],
}, total=False)

ModelNeaimsFiltersResponseDoc = TypedDict('ModelNeaimsFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNeaimsFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNeaimsFiltersResponse = TypedDict('ModelNeaimsFiltersResponse', {
    'currencies': NotRequired[list[ModelNeaimsLookupItem]],
    'experience_levels': NotRequired[list[ModelNeaimsLookupItem]],
    'industries': NotRequired[list[ModelNeaimsLookupItem]],
    'job_types': NotRequired[list[ModelNeaimsLookupItem]],
    'locations': NotRequired[list[str]],
    'max_per_page': NotRequired[int],
    'note': NotRequired[str],
    'work_styles': NotRequired[list[ModelNeaimsLookupItem]],
}, total=False)

ModelNeaimsLookupItem = TypedDict('ModelNeaimsLookupItem', {
    'description': NotRequired[str],
    'id': NotRequired[str],
    'is_active': NotRequired[bool],
    'name': NotRequired[str],
    'sort_order': NotRequired[int],
}, total=False)

ModelNcsSuggestResponseDoc = TypedDict('ModelNcsSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNcsSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNcsSuggestResponse = TypedDict('ModelNcsSuggestResponse', {
    'count': NotRequired[int],
    'q': NotRequired[str],
    'suggestions': NotRequired[list[ModelNcsSuggestion]],
    'type': NotRequired[str],
}, total=False)

ModelNcsSuggestion = TypedDict('ModelNcsSuggestion', {
    'id': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelNcsSearchResponseDoc = TypedDict('ModelNcsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNcsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNcsSearchResponse = TypedDict('ModelNcsSearchResponse', {
    'count': NotRequired[int],
    'jobs': NotRequired[list[dict[str, Any]]],
    'last': NotRequired[bool],
    'message': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
    'total_vacancies': NotRequired[int],
}, total=False)

ModelNcsJobResponseDoc = TypedDict('ModelNcsJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNcsJobResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNcsJobResponse = TypedDict('ModelNcsJobResponse', {
    'id': NotRequired[str],
    'job': NotRequired[dict[str, Any]],
    'url': NotRequired[str],
}, total=False)

ModelNcsFunctionalAreasResponseDoc = TypedDict('ModelNcsFunctionalAreasResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNcsFunctionalAreasResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNcsFunctionalAreasResponse = TypedDict('ModelNcsFunctionalAreasResponse', {
    'area': NotRequired[ModelNcsFunctionalArea],
    'areas': NotRequired[list[ModelNcsFunctionalArea]],
    'count': NotRequired[int],
    'roles': NotRequired[list[ModelNcsFunctionalRole]],
    'source': NotRequired[str],
}, total=False)

ModelNcsFunctionalRole = TypedDict('ModelNcsFunctionalRole', {
    'area_id': NotRequired[int],
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelNcsFunctionalArea = TypedDict('ModelNcsFunctionalArea', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelNcsFiltersResponseDoc = TypedDict('ModelNcsFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelNcsFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelNcsFiltersResponse = TypedDict('ModelNcsFiltersResponse', {
    'experience_ranges': NotRequired[list[ModelNcsRangeChoice]],
    'genders': NotRequired[list[str]],
    'job_types': NotRequired[list[str]],
    'max_page_size': NotRequired[int],
    'options': NotRequired[dict[str, Any]],
    'params': NotRequired[list[ModelNcsFilterParam]],
    'posted_within_days': NotRequired[list[int]],
    'radius_km': NotRequired[list[int]],
    'salary_ranges': NotRequired[list[ModelNcsRangeChoice]],
    'sorts': NotRequired[list[str]],
}, total=False)

ModelNcsRangeChoice = TypedDict('ModelNcsRangeChoice', {
    'label': NotRequired[str],
    'max': NotRequired[int],
    'min': NotRequired[int],
}, total=False)

ModelNcsFilterParam = TypedDict('ModelNcsFilterParam', {
    'note': NotRequired[str],
    'param': NotRequired[str],
    'source': NotRequired[str],
}, total=False)

ModelMymsdSearchResponseDoc = TypedDict('ModelMymsdSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMymsdSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMymsdSearchResponse = TypedDict('ModelMymsdSearchResponse', {
    'count': NotRequired[int],
    'total_vacancies': NotRequired[int],
    'vacancies': NotRequired[list[ModelMymsdVacancySummary]],
}, total=False)

ModelMymsdVacancySummary = TypedDict('ModelMymsdVacancySummary', {
    'display_pay_on_listing': NotRequired[bool],
    'external': NotRequired[bool],
    'full_part_time': NotRequired[str],
    'has_cwsc': NotRequired[bool],
    'industry': NotRequired[ModelMymsdCodeValue],
    'is_external': NotRequired[bool],
    'locations': NotRequired[ModelMymsdSummaryLocations],
    'maximum_pay': NotRequired[float],
    'minimum_pay': NotRequired[float],
    'occupation': NotRequired[ModelMymsdOccupation],
    'pay_type': NotRequired[str],
    'posting_end_date': NotRequired[str],
    'posting_start_date': NotRequired[str],
    'record_id': NotRequired[str],
    'search_relevance_score': NotRequired[float],
    'status': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'vacancy_id': NotRequired[str],
    'vacancy_type': NotRequired[str],
    'workplace_arrangement': NotRequired[str],
}, total=False)

ModelMymsdOccupation = TypedDict('ModelMymsdOccupation', {
    'code': NotRequired[str],
    'group': NotRequired[ModelMymsdOccupationGroup],
    'name': NotRequired[str],
}, total=False)

ModelMymsdOccupationGroup = TypedDict('ModelMymsdOccupationGroup', {
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelMymsdSummaryLocations = TypedDict('ModelMymsdSummaryLocations', {
    'districts': NotRequired[list[str]],
    'location_count': NotRequired[int],
    'regions': NotRequired[list[str]],
    'suburbs': NotRequired[list[str]],
}, total=False)

ModelMymsdCodeValue = TypedDict('ModelMymsdCodeValue', {
    'active': NotRequired[bool],
    'category': NotRequired[str],
    'code': NotRequired[str],
    'is_active': NotRequired[bool],
    'value': NotRequired[str],
}, total=False)

ModelMymsdLocationsResponseDoc = TypedDict('ModelMymsdLocationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMymsdLocationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMymsdLocationsResponse = TypedDict('ModelMymsdLocationsResponse', {
    'limit': NotRequired[int],
    'mode': NotRequired[str],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelMymsdLocationNode]],
    'total': NotRequired[int],
}, total=False)

ModelMymsdLocationNode = TypedDict('ModelMymsdLocationNode', {
    'children': NotRequired[list[ModelMymsdLocationNode]],
    'code': NotRequired[str],
    'level': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelMymsdJobResponseDoc = TypedDict('ModelMymsdJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMymsdVacancy],
    'msg': NotRequired[str],
}, total=False)

ModelMymsdVacancy = TypedDict('ModelMymsdVacancy', {
    'competencies': NotRequired[ModelMymsdCompetencies],
    'credential_endorsements': NotRequired[list[ModelMymsdCodeValue]],
    'credentials': NotRequired[list[ModelMymsdCodeValue]],
    'description_html': NotRequired[str],
    'description_text': NotRequired[str],
    'display_pay_on_listing': NotRequired[bool],
    'employment_end_date': NotRequired[str],
    'expected_hire_date': NotRequired[str],
    'experience_required': NotRequired[str],
    'full_part_time': NotRequired[str],
    'hire_date_type': NotRequired[str],
    'industry': NotRequired[ModelMymsdCodeValue],
    'is_public': NotRequired[bool],
    'locations': NotRequired[list[ModelMymsdVacancyLocation]],
    'maximum_pay': NotRequired[float],
    'minimum_pay': NotRequired[float],
    'occupation': NotRequired[ModelMymsdOccupation],
    'on_the_job_training_provided': NotRequired[str],
    'other_qualifications': NotRequired[list[str]],
    'pay_type': NotRequired[str],
    'posting_end_date': NotRequired[str],
    'posting_start_date': NotRequired[str],
    'posting_type': NotRequired[str],
    'pre_employment_checks': NotRequired[list[str]],
    'selling_points': NotRequired[list[str]],
    'status': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'vacancy_id': NotRequired[str],
    'vacancy_type': NotRequired[str],
    'weekly_hours': NotRequired[float],
    'work_days': NotRequired[list[str]],
    'work_hours': NotRequired[list[str]],
    'work_schedule': NotRequired[str],
    'workplace_arrangement': NotRequired[str],
}, total=False)

ModelMymsdVacancyLocation = TypedDict('ModelMymsdVacancyLocation', {
    'district': NotRequired[ModelMymsdCodeValue],
    'region': NotRequired[ModelMymsdCodeValue],
    'suburb': NotRequired[ModelMymsdCodeValue],
}, total=False)

ModelMymsdCompetencies = TypedDict('ModelMymsdCompetencies', {
    'language_proficiencies': NotRequired[list[ModelMymsdLanguageProficiency]],
    'skills': NotRequired[list[ModelMymsdCodeValue]],
    'strengths': NotRequired[list[ModelMymsdCodeValue]],
}, total=False)

ModelMymsdLanguageProficiency = TypedDict('ModelMymsdLanguageProficiency', {
    'language': NotRequired[ModelMymsdCodeValue],
    'proficiencies': NotRequired[list[ModelMymsdCodeValue]],
}, total=False)

ModelMymsdFiltersResponseDoc = TypedDict('ModelMymsdFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMymsdFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMymsdFiltersResponse = TypedDict('ModelMymsdFiltersResponse', {
    'location_levels': NotRequired[list[str]],
    'location_modes': NotRequired[list[str]],
    'max_locations': NotRequired[int],
    'max_query_length': NotRequired[int],
    'occupation_groups': NotRequired[list[ModelMymsdOccupationGroupValue]],
}, total=False)

ModelMymsdOccupationGroupValue = TypedDict('ModelMymsdOccupationGroupValue', {
    'code': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelMycareersfutureSkillsResponseDoc = TypedDict('ModelMycareersfutureSkillsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMycareersfutureSkillSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMycareersfutureSkillSuggestResponse = TypedDict('ModelMycareersfutureSkillSuggestResponse', {
    'query': NotRequired[str],
    'skills': NotRequired[list[ModelMycareersfutureSkill]],
    'source_url': NotRequired[str],
}, total=False)

ModelMycareersfutureSkill = TypedDict('ModelMycareersfutureSkill', {
    'confidence': NotRequired[float],
    'is_key_skill': NotRequired[bool],
    'skill': NotRequired[str],
    'uuid': NotRequired[str],
}, total=False)

ModelMycareersfutureFiltersResponseDoc = TypedDict('ModelMycareersfutureFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMycareersfutureFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMycareersfutureFiltersResponse = TypedDict('ModelMycareersfutureFiltersResponse', {
    'categories': NotRequired[list[ModelMycareersfutureNamedValue]],
    'districts': NotRequired[list[ModelMycareersfutureDistrictValue]],
    'employment_types': NotRequired[list[ModelMycareersfutureNamedValue]],
    'flexible_work_arrangements': NotRequired[list[ModelMycareersfutureNamedValue]],
    'job_languages': NotRequired[list[ModelMycareersfutureNamedValueString]],
    'page_size': NotRequired[ModelMycareersfutureIntRange],
    'position_levels': NotRequired[list[ModelMycareersfutureNamedValue]],
    'posting_companies': NotRequired[list[ModelMycareersfutureNamedValueString]],
    'regions': NotRequired[list[ModelMycareersfutureRegion]],
    'result_window': NotRequired[int],
    'schemes': NotRequired[list[ModelMycareersfutureSchemeValue]],
    'sorts': NotRequired[list[ModelMycareersfutureNamedValueString]],
}, total=False)

ModelMycareersfutureNamedValueString = TypedDict('ModelMycareersfutureNamedValueString', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelMycareersfutureSchemeValue = TypedDict('ModelMycareersfutureSchemeValue', {
    'id': NotRequired[int],
    'link': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelMycareersfutureRegion = TypedDict('ModelMycareersfutureRegion', {
    'district_ids': NotRequired[list[int]],
    'region': NotRequired[str],
}, total=False)

ModelMycareersfutureNamedValue = TypedDict('ModelMycareersfutureNamedValue', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelMycareersfutureIntRange = TypedDict('ModelMycareersfutureIntRange', {
    'max': NotRequired[int],
    'min': NotRequired[int],
}, total=False)

ModelMycareersfutureDistrictValue = TypedDict('ModelMycareersfutureDistrictValue', {
    'id': NotRequired[int],
    'location': NotRequired[str],
    'region': NotRequired[str],
    'sectors': NotRequired[str],
}, total=False)

ModelMycareersfutureSearchResponseDoc = TypedDict('ModelMycareersfutureSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMycareersfutureSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMycareersfutureSearchResponse = TypedDict('ModelMycareersfutureSearchResponse', {
    'count_without_filters': NotRequired[int],
    'jobs': NotRequired[list[ModelMycareersfutureJob]],
    'last_page': NotRequired[int],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'search_ranking_id': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMycareersfutureJob = TypedDict('ModelMycareersfutureJob', {
    'address': NotRequired[ModelMycareersfutureAddress],
    'categories': NotRequired[list[ModelMycareersfutureCategory]],
    'company_match_score': NotRequired[float],
    'description': NotRequired[str],
    'employment_types': NotRequired[list[ModelMycareersfutureEmploymentType]],
    'flexible_work_arrangements': NotRequired[list[ModelMycareersfutureFlexibleWorkArrangement]],
    'hiring_company': NotRequired[ModelMycareersfutureCompany],
    'job_role_score': NotRequired[float],
    'job_titles': NotRequired[list[Any]],
    'links': NotRequired[dict[str, ModelMycareersfutureLink]],
    'metadata': NotRequired[ModelMycareersfutureMetadata],
    'minimum_years_experience': NotRequired[int],
    'number_of_vacancies': NotRequired[int],
    'occupation_id': NotRequired[str],
    'other_requirements': NotRequired[str],
    'position_levels': NotRequired[list[ModelMycareersfuturePositionLevel]],
    'posted_company': NotRequired[ModelMycareersfutureCompany],
    'psd_url': NotRequired[str],
    'recency_score': NotRequired[float],
    'retriever_score': NotRequired[float],
    'salary': NotRequired[ModelMycareersfutureSalary],
    'schemes': NotRequired[list[ModelMycareersfutureJobScheme]],
    'score': NotRequired[float],
    'screening_questions': NotRequired[list[Any]],
    'shift_pattern': NotRequired[Any],
    'skills': NotRequired[list[ModelMycareersfutureSkill]],
    'skills_match_score': NotRequired[float],
    'source_code': NotRequired[str],
    'ssec_eqa': NotRequired[str],
    'ssec_fos': NotRequired[str],
    'ssoc_code': NotRequired[str],
    'ssoc_version': NotRequired[str],
    'status': NotRequired[ModelMycareersfutureStatus],
    'title': NotRequired[str],
    'title_match_score': NotRequired[float],
    'url': NotRequired[str],
    'uuid': NotRequired[str],
    'working_hours': NotRequired[str],
}, total=False)

ModelMycareersfutureStatus = TypedDict('ModelMycareersfutureStatus', {
    'id': NotRequired[str],
    'job_status': NotRequired[str],
}, total=False)

ModelMycareersfutureJobScheme = TypedDict('ModelMycareersfutureJobScheme', {
    'expiry_date': NotRequired[str],
    'scheme': NotRequired[ModelMycareersfutureScheme],
    'start_date': NotRequired[str],
    'sub_scheme': NotRequired[ModelMycareersfutureSubScheme],
}, total=False)

ModelMycareersfutureSubScheme = TypedDict('ModelMycareersfutureSubScheme', {
    'id': NotRequired[int],
    'links': NotRequired[dict[str, ModelMycareersfutureLink]],
    'programme': NotRequired[str],
    'scheme_id': NotRequired[int],
}, total=False)

ModelMycareersfutureLink = TypedDict('ModelMycareersfutureLink', {
    'href': NotRequired[str],
}, total=False)

ModelMycareersfutureScheme = TypedDict('ModelMycareersfutureScheme', {
    'id': NotRequired[int],
    'links': NotRequired[dict[str, ModelMycareersfutureLink]],
    'scheme': NotRequired[str],
}, total=False)

ModelMycareersfutureSalary = TypedDict('ModelMycareersfutureSalary', {
    'maximum': NotRequired[int],
    'minimum': NotRequired[int],
    'type': NotRequired[ModelMycareersfutureSalaryType],
}, total=False)

ModelMycareersfutureSalaryType = TypedDict('ModelMycareersfutureSalaryType', {
    'id': NotRequired[int],
    'salary_type': NotRequired[str],
}, total=False)

ModelMycareersfutureCompany = TypedDict('ModelMycareersfutureCompany', {
    'addresses': NotRequired[list[ModelMycareersfutureCompanyAddress]],
    'badges': NotRequired[list[ModelMycareersfutureBadge]],
    'company_url': NotRequired[str],
    'description': NotRequired[str],
    'employee_count': NotRequired[int],
    'last_sync_date': NotRequired[str],
    'links': NotRequired[dict[str, ModelMycareersfutureLink]],
    'logo_file_name': NotRequired[str],
    'logo_upload_path': NotRequired[str],
    'name': NotRequired[str],
    'responsive_employer': NotRequired[ModelMycareersfutureResponsiveEmployer],
    'ssic_code': NotRequired[str],
    'ssic_code2020': NotRequired[str],
    'ssic_description2020': NotRequired[str],
    'uen': NotRequired[str],
}, total=False)

ModelMycareersfutureResponsiveEmployer = TypedDict('ModelMycareersfutureResponsiveEmployer', {
    'is_responsive': NotRequired[bool],
}, total=False)

ModelMycareersfutureBadge = TypedDict('ModelMycareersfutureBadge', {
    'badge_code': NotRequired[str],
    'badge_name': NotRequired[str],
    'badge_type': NotRequired[str],
    'description': NotRequired[str],
    'expiry_date': NotRequired[str],
    'source': NotRequired[str],
    'start_date': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMycareersfutureCompanyAddress = TypedDict('ModelMycareersfutureCompanyAddress', {
    'block': NotRequired[str],
    'building': NotRequired[str],
    'floor': NotRequired[str],
    'postal_code': NotRequired[str],
    'purpose': NotRequired[str],
    'source': NotRequired[str],
    'street': NotRequired[str],
    'unit': NotRequired[str],
}, total=False)

ModelMycareersfuturePositionLevel = TypedDict('ModelMycareersfuturePositionLevel', {
    'id': NotRequired[int],
    'position': NotRequired[str],
}, total=False)

ModelMycareersfutureMetadata = TypedDict('ModelMycareersfutureMetadata', {
    'created_at': NotRequired[str],
    'created_by': NotRequired[str],
    'deleted_at': NotRequired[str],
    'edit_count': NotRequired[int],
    'email_recipient': NotRequired[str],
    'expiry_date': NotRequired[str],
    'is_hide_company_address': NotRequired[bool],
    'is_hide_employer_name': NotRequired[bool],
    'is_hide_hiring_employer_name': NotRequired[bool],
    'is_hide_salary': NotRequired[bool],
    'is_jd_enhanced': NotRequired[bool],
    'is_posted_on_behalf': NotRequired[bool],
    'job_details_url': NotRequired[str],
    'job_post_id': NotRequired[str],
    'matched_skills_score': NotRequired[float],
    'new_posting_date': NotRequired[str],
    'original_posting_date': NotRequired[str],
    'repost_count': NotRequired[int],
    'total_number_job_application': NotRequired[int],
    'total_number_of_view': NotRequired[int],
    'updated_at': NotRequired[str],
}, total=False)

ModelMycareersfutureFlexibleWorkArrangement = TypedDict('ModelMycareersfutureFlexibleWorkArrangement', {
    'flexible_work_arrangement': NotRequired[str],
    'id': NotRequired[int],
}, total=False)

ModelMycareersfutureEmploymentType = TypedDict('ModelMycareersfutureEmploymentType', {
    'employment_type': NotRequired[str],
    'id': NotRequired[int],
}, total=False)

ModelMycareersfutureCategory = TypedDict('ModelMycareersfutureCategory', {
    'category': NotRequired[str],
    'id': NotRequired[int],
}, total=False)

ModelMycareersfutureAddress = TypedDict('ModelMycareersfutureAddress', {
    'block': NotRequired[str],
    'building': NotRequired[str],
    'districts': NotRequired[list[ModelMycareersfutureDistrict]],
    'floor': NotRequired[str],
    'foreign_address1': NotRequired[str],
    'foreign_address2': NotRequired[str],
    'is_overseas': NotRequired[bool],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'overseas_country': NotRequired[str],
    'postal_code': NotRequired[str],
    'street': NotRequired[str],
    'unit': NotRequired[str],
}, total=False)

ModelMycareersfutureDistrict = TypedDict('ModelMycareersfutureDistrict', {
    'id': NotRequired[int],
    'location': NotRequired[str],
    'region': NotRequired[str],
    'region_id': NotRequired[str],
    'sectors': NotRequired[list[str]],
}, total=False)

ModelMycareersfutureTitlesResponseDoc = TypedDict('ModelMycareersfutureTitlesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMycareersfutureJobTitleSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMycareersfutureJobTitleSuggestResponse = TypedDict('ModelMycareersfutureJobTitleSuggestResponse', {
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'titles': NotRequired[list[ModelMycareersfutureJobTitle]],
}, total=False)

ModelMycareersfutureJobTitle = TypedDict('ModelMycareersfutureJobTitle', {
    'id': NotRequired[int],
    'job_title': NotRequired[str],
}, total=False)

ModelMycareersfutureJobResponseDoc = TypedDict('ModelMycareersfutureJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMycareersfutureJob],
    'msg': NotRequired[str],
}, total=False)

ModelMycareersfutureCompanyJobsResponseDoc = TypedDict('ModelMycareersfutureCompanyJobsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMycareersfutureCompanyJobsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMycareersfutureCompanyJobsResponse = TypedDict('ModelMycareersfutureCompanyJobsResponse', {
    'jobs': NotRequired[list[ModelMycareersfutureJob]],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'uen': NotRequired[str],
}, total=False)

ModelMycareersfutureCompanyResponseDoc = TypedDict('ModelMycareersfutureCompanyResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMycareersfutureCompany],
    'msg': NotRequired[str],
}, total=False)

ModelMycareersfutureCompaniesResponseDoc = TypedDict('ModelMycareersfutureCompaniesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMycareersfutureCompanySearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMycareersfutureCompanySearchResponse = TypedDict('ModelMycareersfutureCompanySearchResponse', {
    'companies': NotRequired[list[ModelMycareersfutureCompany]],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMpsvSearchResponseDoc = TypedDict('ModelMpsvSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMpsvSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMpsvSearchResponse = TypedDict('ModelMpsvSearchResponse', {
    'count': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'results': NotRequired[list[ModelMpsvSearchItem]],
    'sort': NotRequired[str],
    'total_positions': NotRequired[int],
}, total=False)

ModelMpsvSearchItem = TypedDict('ModelMpsvSearchItem', {
    'asylum': NotRequired[bool],
    'blue_card': NotRequired[bool],
    'changed_at': NotRequired[str],
    'duty_breach_at': NotRequired[str],
    'employee_card': NotRequired[bool],
    'employer': NotRequired[ModelMpsvSearchEmployer],
    'expires_at': NotRequired[str],
    'id': NotRequired[int],
    'illegal_work_at': NotRequired[str],
    'min_education': NotRequired[ModelMpsvCodeRef],
    'monthly_wage_from': NotRequired[float],
    'monthly_wage_to': NotRequired[float],
    'non_eu_foreigners': NotRequired[bool],
    'place_of_work': NotRequired[ModelMpsvSearchPlaceOfWork],
    'positions': NotRequired[int],
    'profession': NotRequired[str],
    'publication': NotRequired[ModelMpsvCodeRef],
    'reference_number': NotRequired[str],
    'status': NotRequired[ModelMpsvCodeRef],
    'url': NotRequired[str],
    'wage_type': NotRequired[ModelMpsvCodeRef],
}, total=False)

ModelMpsvCodeRef = TypedDict('ModelMpsvCodeRef', {
    'code': NotRequired[str],
    'id': NotRequired[int],
    'label': NotRequired[str],
}, total=False)

ModelMpsvSearchPlaceOfWork = TypedDict('ModelMpsvSearchPlaceOfWork', {
    'address_id': NotRequired[int],
    'districts': NotRequired[list[Any]],
    'free_address': NotRequired[str],
    'id': NotRequired[int],
    'municipality': NotRequired[ModelMpsvSearchMunicipality],
    'type': NotRequired[ModelMpsvCodeRef],
    'workplace': NotRequired[ModelMpsvSearchWorkplace],
}, total=False)

ModelMpsvSearchWorkplace = TypedDict('ModelMpsvSearchWorkplace', {
    'address_id': NotRequired[int],
    'email': NotRequired[str],
    'employer_id': NotRequired[int],
    'icp': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'phone': NotRequired[str],
    'source': NotRequired[str],
    'source_type': NotRequired[str],
    'valid_from': NotRequired[int],
    'valid_to': NotRequired[int],
}, total=False)

ModelMpsvSearchMunicipality = TypedDict('ModelMpsvSearchMunicipality', {
    'code': NotRequired[str],
    'district': NotRequired[ModelMpsvCodeRef],
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelMpsvSearchEmployer = TypedDict('ModelMpsvSearchEmployer', {
    'ico': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelMpsvRegionsResponseDoc = TypedDict('ModelMpsvRegionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMpsvRegionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMpsvRegionsResponse = TypedDict('ModelMpsvRegionsResponse', {
    'regions': NotRequired[list[ModelMpsvRegion]],
}, total=False)

ModelMpsvRegion = TypedDict('ModelMpsvRegion', {
    'code': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'nuts_code': NotRequired[str],
    'valid_from': NotRequired[str],
    'valid_to': NotRequired[str],
}, total=False)

ModelMpsvMunicipalitiesResponseDoc = TypedDict('ModelMpsvMunicipalitiesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMpsvMunicipalitiesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMpsvMunicipalitiesResponse = TypedDict('ModelMpsvMunicipalitiesResponse', {
    'count': NotRequired[int],
    'district_id': NotRequired[int],
    'municipalities': NotRequired[list[ModelMpsvMunicipality]],
}, total=False)

ModelMpsvMunicipality = TypedDict('ModelMpsvMunicipality', {
    'code': NotRequired[str],
    'district': NotRequired[ModelMpsvDistrict],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'status_code': NotRequired[str],
    'valid_from': NotRequired[str],
    'valid_to': NotRequired[str],
}, total=False)

ModelMpsvDistrict = TypedDict('ModelMpsvDistrict', {
    'code': NotRequired[str],
    'id': NotRequired[int],
    'lau_code': NotRequired[str],
    'name': NotRequired[str],
    'neighbour_districts': NotRequired[Any],
    'region': NotRequired[ModelMpsvRegion],
    'valid_from': NotRequired[str],
    'valid_to': NotRequired[str],
}, total=False)

ModelMpsvJobResponseDoc = TypedDict('ModelMpsvJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMpsvJobDetail],
    'msg': NotRequired[str],
}, total=False)

ModelMpsvJobDetail = TypedDict('ModelMpsvJobDetail', {
    'agency_consent_agency': NotRequired[bool],
    'agency_consent_user': NotRequired[bool],
    'asylum': NotRequired[bool],
    'benefits': NotRequired[list[ModelMpsvJobBenefit]],
    'blue_card': NotRequired[bool],
    'blue_card_positions': NotRequired[int],
    'central_evidence': NotRequired[ModelMpsvJobCentralEvidence],
    'central_evidence_from': NotRequired[str],
    'changed_at': NotRequired[str],
    'commitment_period_id': NotRequired[int],
    'contact_person_id': NotRequired[int],
    'created_at': NotRequired[str],
    'cz_isco_id': NotRequired[int],
    'details': NotRequired[str],
    'duty_breach_at': NotRequired[str],
    'employee_card': NotRequired[bool],
    'employee_card_positions': NotRequired[int],
    'employer': NotRequired[ModelMpsvJobEmployer],
    'employer_id': NotRequired[int],
    'employment_relations': NotRequired[list[ModelMpsvJobCodeRef]],
    'end_date': NotRequired[str],
    'expires_at': NotRequired[str],
    'extraordinary_visa': NotRequired[bool],
    'first_contact': NotRequired[ModelMpsvJobFirstContact],
    'hours_per_week': NotRequired[float],
    'id': NotRequired[int],
    'illegal_work_at': NotRequired[str],
    'labour_office_id': NotRequired[int],
    'message_for_labour_office': NotRequired[str],
    'min_education_id': NotRequired[int],
    'monthly_wage_from': NotRequired[float],
    'monthly_wage_to': NotRequired[float],
    'non_eu_foreigners': NotRequired[bool],
    'place_of_work': NotRequired[ModelMpsvJobPlaceOfWork],
    'positions': NotRequired[int],
    'prepared_by': NotRequired[str],
    'profession': NotRequired[str],
    'public_administration': NotRequired[bool],
    'publication_id': NotRequired[int],
    'qualified_employee': NotRequired[bool],
    'reference_number': NotRequired[str],
    'required_education': NotRequired[list[Any]],
    'required_languages': NotRequired[list[ModelMpsvJobLanguage]],
    'required_occupations': NotRequired[list[Any]],
    'required_skills': NotRequired[list[ModelMpsvJobSkill]],
    'shift_id': NotRequired[int],
    'source': NotRequired[str],
    'source_type': NotRequired[str],
    'start_date': NotRequired[str],
    'status_id': NotRequired[int],
    'suitable_for': NotRequired[list[ModelMpsvJobCodeRef]],
    'system_changed_at': NotRequired[str],
    'ttp_period': NotRequired[int],
    'url': NotRequired[str],
    'url_address': NotRequired[str],
    'wage_type_id': NotRequired[int],
}, total=False)

ModelMpsvJobCodeRef = TypedDict('ModelMpsvJobCodeRef', {
    'id': NotRequired[int],
    'item_id': NotRequired[int],
}, total=False)

ModelMpsvJobSkill = TypedDict('ModelMpsvJobSkill', {
    'id': NotRequired[int],
    'skill_id': NotRequired[int],
    'text': NotRequired[str],
}, total=False)

ModelMpsvJobLanguage = TypedDict('ModelMpsvJobLanguage', {
    'id': NotRequired[int],
    'language_id': NotRequired[int],
    'level_id': NotRequired[int],
    'text': NotRequired[str],
}, total=False)

ModelMpsvJobPlaceOfWork = TypedDict('ModelMpsvJobPlaceOfWork', {
    'address': NotRequired[Any],
    'address_id': NotRequired[int],
    'district_ids': NotRequired[list[int]],
    'free_address': NotRequired[str],
    'id': NotRequired[int],
    'municipality_id': NotRequired[int],
    'source': NotRequired[str],
    'source_type': NotRequired[str],
    'type_id': NotRequired[int],
    'workplace': NotRequired[ModelMpsvJobWorkplace],
    'workplace_id': NotRequired[int],
}, total=False)

ModelMpsvJobWorkplace = TypedDict('ModelMpsvJobWorkplace', {
    'address_id': NotRequired[int],
    'email': NotRequired[str],
    'employer_id': NotRequired[int],
    'icp': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'phone': NotRequired[str],
    'source': NotRequired[str],
    'source_type': NotRequired[str],
    'valid_from': NotRequired[str],
    'valid_to': NotRequired[str],
}, total=False)

ModelMpsvJobFirstContact = TypedDict('ModelMpsvJobFirstContact', {
    'contact_at': NotRequired[str],
    'contact_methods': NotRequired[list[Any]],
    'id': NotRequired[int],
    'phone_at': NotRequired[str],
    'selection_at': NotRequired[str],
    'selection_place': NotRequired[Any],
    'source': NotRequired[str],
    'source_type': NotRequired[str],
    'where': NotRequired[ModelMpsvJobContactWhere],
    'whom': NotRequired[ModelMpsvJobContactPerson],
}, total=False)

ModelMpsvJobContactPerson = TypedDict('ModelMpsvJobContactPerson', {
    'contact_person_id': NotRequired[int],
    'email': NotRequired[str],
    'first_name': NotRequired[str],
    'id': NotRequired[int],
    'last_name': NotRequired[str],
    'phone': NotRequired[str],
    'position': NotRequired[str],
    'title_after': NotRequired[str],
    'title_before': NotRequired[str],
}, total=False)

ModelMpsvJobContactWhere = TypedDict('ModelMpsvJobContactWhere', {
    'address': NotRequired[Any],
    'address_id': NotRequired[int],
    'email': NotRequired[str],
    'id': NotRequired[int],
    'phone': NotRequired[str],
    'place': NotRequired[str],
    'workplace': NotRequired[ModelMpsvJobWorkplace],
    'workplace_id': NotRequired[int],
}, total=False)

ModelMpsvJobEmployer = TypedDict('ModelMpsvJobEmployer', {
    'ico': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelMpsvJobCentralEvidence = TypedDict('ModelMpsvJobCentralEvidence', {
    'central_evidence_id': NotRequired[Any],
    'exclusion_justification': NotRequired[Any],
    'exclusion_reason_name': NotRequired[Any],
    'exclusion_state_code': NotRequired[Any],
    'exclusion_state_name': NotRequired[Any],
    'filled_positions': NotRequired[int],
    'free_positions': NotRequired[int],
    'offered_positions': NotRequired[int],
    'reserved_application_approved': NotRequired[int],
    'reserved_application_filed': NotRequired[int],
}, total=False)

ModelMpsvJobBenefit = TypedDict('ModelMpsvJobBenefit', {
    'benefit_id': NotRequired[int],
    'description': NotRequired[str],
    'id': NotRequired[int],
    'source': NotRequired[str],
    'source_type': NotRequired[str],
}, total=False)

ModelMpsvDistrictsResponseDoc = TypedDict('ModelMpsvDistrictsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMpsvDistrictsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMpsvDistrictsResponse = TypedDict('ModelMpsvDistrictsResponse', {
    'count': NotRequired[int],
    'districts': NotRequired[list[ModelMpsvDistrict]],
}, total=False)

ModelMpsvCodelistResponseDoc = TypedDict('ModelMpsvCodelistResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMpsvCodelistResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMpsvCodelistResponse = TypedDict('ModelMpsvCodelistResponse', {
    'codelists': NotRequired[list[ModelMpsvCodelistInfo]],
    'count': NotRequired[int],
    'items': NotRequired[list[ModelMpsvCodelistItem]],
    'name': NotRequired[str],
}, total=False)

ModelMpsvCodelistItem = TypedDict('ModelMpsvCodelistItem', {
    'code': NotRequired[str],
    'codelist': NotRequired[str],
    'id': NotRequired[int],
    'items': NotRequired[Any],
    'label': NotRequired[str],
    'properties': NotRequired[Any],
    'valid_from': NotRequired[str],
    'valid_to': NotRequired[str],
}, total=False)

ModelMpsvCodelistInfo = TypedDict('ModelMpsvCodelistInfo', {
    'name': NotRequired[str],
    'properties': NotRequired[str],
    'used_for': NotRequired[str],
}, total=False)

ModelMetajobsSearchResponseDoc = TypedDict('ModelMetajobsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMetajobsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMetajobsSearchResponse = TypedDict('ModelMetajobsSearchResponse', {
    'jobs': NotRequired[list[ModelMetajobsMetaJobSearchResult]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMetajobsMetaJobSearchResult = TypedDict('ModelMetajobsMetaJobSearchResult', {
    'id': NotRequired[str],
    'locations': NotRequired[list[str]],
    'sub_teams': NotRequired[list[str]],
    'teams': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMetajobsListResponseDoc = TypedDict('ModelMetajobsListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMetajobsListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelMetajobsListResponse = TypedDict('ModelMetajobsListResponse', {
    'listings': NotRequired[list[ModelMetajobsMetaJobListing]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelMetajobsMetaJobListing = TypedDict('ModelMetajobsMetaJobListing', {
    'id': NotRequired[str],
    'last_modified': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelMetajobsJobResponseDoc = TypedDict('ModelMetajobsJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMetajobsMetaJob],
    'msg': NotRequired[str],
}, total=False)

ModelMetajobsMetaJob = TypedDict('ModelMetajobsMetaJob', {
    'compensation_country': NotRequired[str],
    'compensation_max': NotRequired[str],
    'compensation_min': NotRequired[str],
    'departments': NotRequired[list[str]],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'locations': NotRequired[list[str]],
    'minimum_qualifications': NotRequired[list[str]],
    'preferred_qualifications': NotRequired[list[str]],
    'responsibilities': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKarirhubVacancyResponseDoc = TypedDict('ModelKarirhubVacancyResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKarirhubVacancyResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKarirhubVacancyResponse = TypedDict('ModelKarirhubVacancyResponse', {
    'id': NotRequired[str],
    'url': NotRequired[str],
    'vacancy': NotRequired[dict[str, Any]],
}, total=False)

ModelKarirhubSkillsResponseDoc = TypedDict('ModelKarirhubSkillsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKarirhubSkillsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKarirhubSkillsResponse = TypedDict('ModelKarirhubSkillsResponse', {
    'count': NotRequired[int],
    'last_page': NotRequired[int],
    'page': NotRequired[int],
    'skills': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
}, total=False)

ModelKarirhubSearchResponseDoc = TypedDict('ModelKarirhubSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKarirhubSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKarirhubSearchResponse = TypedDict('ModelKarirhubSearchResponse', {
    'count': NotRequired[int],
    'from': NotRequired[int],
    'last_page': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'to': NotRequired[int],
    'total': NotRequired[int],
    'vacancies': NotRequired[list[ModelKarirhubVacancy]],
}, total=False)

ModelKarirhubVacancy = TypedDict('ModelKarirhubVacancy', {
    'available_quota': NotRequired[int],
    'canceled': NotRequired[int],
    'city_name': NotRequired[str],
    'company_id': NotRequired[str],
    'company_logo_uri': NotRequired[str],
    'company_name': NotRequired[str],
    'created_at': NotRequired[str],
    'education_id': NotRequired[str],
    'employer_average_rating': NotRequired[str],
    'employer_id': NotRequired[str],
    'expires_at': NotRequired[int],
    'forbidden_disability_keys': NotRequired[list[str]],
    'id': NotRequired[str],
    'industry_id': NotRequired[str],
    'industry_name': NotRequired[str],
    'interviewed': NotRequired[int],
    'job_function_id': NotRequired[str],
    'job_function_name': NotRequired[str],
    'job_id': NotRequired[str],
    'job_type_id': NotRequired[str],
    'job_type_name': NotRequired[str],
    'location_point': NotRequired[ModelKarirhubLocationPoint],
    'locations': NotRequired[list[str]],
    'max_salary_amount': NotRequired[float],
    'max_salary_currency': NotRequired[str],
    'min_salary_amount': NotRequired[float],
    'min_salary_currency': NotRequired[str],
    'physical_condition': NotRequired[str],
    'platform_id': NotRequired[str],
    'platform_link': NotRequired[str],
    'platform_logo': NotRequired[str],
    'platform_name': NotRequired[str],
    'platform_type': NotRequired[str],
    'published_at': NotRequired[int],
    'quota': NotRequired[int],
    'rejected': NotRequired[int],
    'show_salary': NotRequired[bool],
    'skill_keys': NotRequired[list[str]],
    'skills': NotRequired[list[str]],
    'title': NotRequired[str],
    'total_applicants': NotRequired[int],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
    'usage_quota': NotRequired[int],
}, total=False)

ModelKarirhubLocationPoint = TypedDict('ModelKarirhubLocationPoint', {
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

ModelKarirhubCodesResponseDoc = TypedDict('ModelKarirhubCodesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKarirhubCodesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKarirhubCodesResponse = TypedDict('ModelKarirhubCodesResponse', {
    'filter': NotRequired[str],
    'items': NotRequired[list[dict[str, Any]]],
    'list': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelJobtechVersionsResponseDoc = TypedDict('ModelJobtechVersionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobtechVersionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobtechVersionsResponse = TypedDict('ModelJobtechVersionsResponse', {
    'count': NotRequired[int],
    'latest': NotRequired[int],
    'versions': NotRequired[list[ModelJobtechVersion]],
}, total=False)

ModelJobtechVersion = TypedDict('ModelJobtechVersion', {
    'timestamp': NotRequired[str],
    'version': NotRequired[int],
}, total=False)

ModelJobtechTypesResponseDoc = TypedDict('ModelJobtechTypesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobtechTypesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobtechTypesResponse = TypedDict('ModelJobtechTypesResponse', {
    'count': NotRequired[int],
    'types': NotRequired[list[str]],
    'version': NotRequired[str],
}, total=False)

ModelJobtechConceptsResponseDoc = TypedDict('ModelJobtechConceptsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobtechConceptsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobtechConceptsResponse = TypedDict('ModelJobtechConceptsResponse', {
    'concepts': NotRequired[list[ModelJobtechConcept]],
    'count': NotRequired[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

ModelJobtechConcept = TypedDict('ModelJobtechConcept', {
    'alternative_labels': NotRequired[list[str]],
    'definition': NotRequired[str],
    'deprecated': NotRequired[bool],
    'deprecated_legacy_id': NotRequired[str],
    'id': NotRequired[str],
    'preferred_label': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelJobtechSearchResponseDoc = TypedDict('ModelJobtechSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobtechSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobtechSearchResponse = TypedDict('ModelJobtechSearchResponse', {
    'freetext_concepts': NotRequired[dict[str, list[str]]],
    'hits': NotRequired[list[ModelJobtechAd]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'positions': NotRequired[int],
    'query_time_in_millis': NotRequired[int],
    'result_time_in_millis': NotRequired[int],
    'stats': NotRequired[list[ModelJobtechStat]],
    'total': NotRequired[int],
}, total=False)

ModelJobtechStat = TypedDict('ModelJobtechStat', {
    'type': NotRequired[str],
    'values': NotRequired[list[ModelJobtechStatValue]],
}, total=False)

ModelJobtechStatValue = TypedDict('ModelJobtechStatValue', {
    'code': NotRequired[str],
    'concept_id': NotRequired[str],
    'count': NotRequired[int],
    'term': NotRequired[str],
}, total=False)

ModelJobtechAd = TypedDict('ModelJobtechAd', {
    'access': NotRequired[str],
    'access_to_own_car': NotRequired[bool],
    'application_contacts': NotRequired[list[ModelJobtechApplicationContact]],
    'application_deadline': NotRequired[str],
    'application_details': NotRequired[ModelJobtechApplicationDetails],
    'description': NotRequired[ModelJobtechDescription],
    'driving_license': NotRequired[list[ModelJobtechTaxonomyItem]],
    'driving_license_required': NotRequired[bool],
    'duration': NotRequired[ModelJobtechTaxonomyItem],
    'employer': NotRequired[ModelJobtechEmployer],
    'employment_type': NotRequired[ModelJobtechTaxonomyItem],
    'experience_required': NotRequired[bool],
    'external_id': NotRequired[str],
    'headline': NotRequired[str],
    'id': NotRequired[str],
    'label': NotRequired[list[str]],
    'last_publication_date': NotRequired[str],
    'logo_url': NotRequired[str],
    'must_have': NotRequired[ModelJobtechRequirements],
    'nice_to_have': NotRequired[ModelJobtechRequirements],
    'number_of_vacancies': NotRequired[int],
    'occupation': NotRequired[ModelJobtechTaxonomyItem],
    'occupation_field': NotRequired[ModelJobtechTaxonomyItem],
    'occupation_group': NotRequired[ModelJobtechTaxonomyItem],
    'original_id': NotRequired[str],
    'publication_date': NotRequired[str],
    'relevance': NotRequired[float],
    'removed': NotRequired[bool],
    'removed_date': NotRequired[str],
    'salary_description': NotRequired[str],
    'salary_type': NotRequired[ModelJobtechTaxonomyItem],
    'scope_of_work': NotRequired[ModelJobtechScopeOfWork],
    'source_type': NotRequired[str],
    'timestamp': NotRequired[int],
    'webpage_url': NotRequired[str],
    'working_hours_type': NotRequired[ModelJobtechTaxonomyItem],
    'workplace_address': NotRequired[ModelJobtechAddress],
    'workplace_addresses': NotRequired[list[ModelJobtechAddress]],
    'workplace_model': NotRequired[ModelJobtechTaxonomyItem],
}, total=False)

ModelJobtechTaxonomyItem = TypedDict('ModelJobtechTaxonomyItem', {
    'concept_id': NotRequired[str],
    'label': NotRequired[str],
    'legacy_ams_taxonomy_id': NotRequired[str],
}, total=False)

ModelJobtechAddress = TypedDict('ModelJobtechAddress', {
    'city': NotRequired[str],
    'coordinates': NotRequired[list[float]],
    'country': NotRequired[str],
    'country_code': NotRequired[str],
    'country_concept_id': NotRequired[str],
    'municipality': NotRequired[str],
    'municipality_code': NotRequired[str],
    'municipality_concept_id': NotRequired[str],
    'postcode': NotRequired[str],
    'region': NotRequired[str],
    'region_code': NotRequired[str],
    'region_concept_id': NotRequired[str],
    'street_address': NotRequired[str],
}, total=False)

ModelJobtechScopeOfWork = TypedDict('ModelJobtechScopeOfWork', {
    'max': NotRequired[int],
    'min': NotRequired[int],
}, total=False)

ModelJobtechRequirements = TypedDict('ModelJobtechRequirements', {
    'education': NotRequired[list[ModelJobtechWeightedItem]],
    'education_level': NotRequired[list[ModelJobtechWeightedItem]],
    'languages': NotRequired[list[ModelJobtechWeightedItem]],
    'skills': NotRequired[list[ModelJobtechWeightedItem]],
    'work_experiences': NotRequired[list[ModelJobtechWeightedItem]],
}, total=False)

ModelJobtechWeightedItem = TypedDict('ModelJobtechWeightedItem', {
    'concept_id': NotRequired[str],
    'label': NotRequired[str],
    'legacy_ams_taxonomy_id': NotRequired[str],
    'weight': NotRequired[int],
}, total=False)

ModelJobtechEmployer = TypedDict('ModelJobtechEmployer', {
    'email': NotRequired[str],
    'name': NotRequired[str],
    'organization_number': NotRequired[str],
    'phone_number': NotRequired[str],
    'url': NotRequired[str],
    'workplace': NotRequired[str],
}, total=False)

ModelJobtechDescription = TypedDict('ModelJobtechDescription', {
    'company_information': NotRequired[str],
    'conditions': NotRequired[str],
    'needs': NotRequired[str],
    'requirements': NotRequired[str],
    'text': NotRequired[str],
    'text_formatted': NotRequired[str],
}, total=False)

ModelJobtechApplicationDetails = TypedDict('ModelJobtechApplicationDetails', {
    'email': NotRequired[str],
    'information': NotRequired[str],
    'other': NotRequired[str],
    'reference': NotRequired[str],
    'url': NotRequired[str],
    'via_af': NotRequired[bool],
}, total=False)

ModelJobtechApplicationContact = TypedDict('ModelJobtechApplicationContact', {
    'contact_type': NotRequired[str],
    'description': NotRequired[str],
    'email': NotRequired[str],
    'name': NotRequired[str],
    'telephone': NotRequired[str],
}, total=False)

ModelJobtechCompleteResponseDoc = TypedDict('ModelJobtechCompleteResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobtechCompleteResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobtechCompleteResponse = TypedDict('ModelJobtechCompleteResponse', {
    'result_time_in_millis': NotRequired[int],
    'time_in_millis': NotRequired[int],
    'typeahead': NotRequired[list[ModelJobtechSuggestion]],
}, total=False)

ModelJobtechSuggestion = TypedDict('ModelJobtechSuggestion', {
    'found_phrase': NotRequired[str],
    'occurrences': NotRequired[int],
    'type': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelJobtechAdResponseDoc = TypedDict('ModelJobtechAdResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobtechAd],
    'msg': NotRequired[str],
}, total=False)

ModelJobsJobResponseDoc = TypedDict('ModelJobsJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobsJob],
    'msg': NotRequired[str],
}, total=False)

ModelJobsJob = TypedDict('ModelJobsJob', {
    'ai_tools_mentioned': NotRequired[list[str]],
    'apply_url': NotRequired[str],
    'benefits_mentioned': NotRequired[list[str]],
    'company': NotRequired[str],
    'company_logo_url': NotRequired[str],
    'compensation': NotRequired[str],
    'compensation_currency': NotRequired[str],
    'compensation_max': NotRequired[float],
    'compensation_min': NotRequired[float],
    'compensation_period': NotRequired[str],
    'department': NotRequired[str],
    'description_html': NotRequired[str],
    'description_text': NotRequired[str],
    'education_equivalent_ok': NotRequired[bool],
    'education_level_required': NotRequired[list[str]],
    'education_preferred': NotRequired[list[str]],
    'education_required': NotRequired[list[str]],
    'employment_type': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'location': NotRequired[str],
    'location_city': NotRequired[str],
    'location_country': NotRequired[str],
    'location_state': NotRequired[str],
    'locations': NotRequired[list[str]],
    'posted_age_text': NotRequired[str],
    'posted_at': NotRequired[str],
    'provider': NotRequired[str],
    'remote': NotRequired[bool],
    'req_id': NotRequired[str],
    'security_clearance_required': NotRequired[list[str]],
    'skills_mentioned': NotRequired[list[str]],
    'team': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'workplace_type': NotRequired[str],
}, total=False)

ModelJobsBoardResponseDoc = TypedDict('ModelJobsBoardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobsBoardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobsBoardResponse = TypedDict('ModelJobsBoardResponse', {
    'company': NotRequired[str],
    'count': NotRequired[int],
    'jobs': NotRequired[list[ModelJobsJob]],
    'provider': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelJobsSignalsResponseDoc = TypedDict('ModelJobsSignalsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobsHiringSignals],
    'msg': NotRequired[str],
}, total=False)

ModelJobsHiringSignals = TypedDict('ModelJobsHiringSignals', {
    'as_of': NotRequired[str],
    'by_department': NotRequired[list[ModelJobsCount]],
    'by_location': NotRequired[list[ModelJobsCount]],
    'company': NotRequired[str],
    'new_last_30d': NotRequired[int],
    'new_last_7d': NotRequired[int],
    'provider': NotRequired[str],
    'remote_count': NotRequired[int],
    'remote_pct': NotRequired[float],
    'sampled_roles': NotRequired[int],
    'source_url': NotRequired[str],
    'top_titles': NotRequired[list[ModelJobsCount]],
    'total_open_roles': NotRequired[int],
}, total=False)

ModelJobsCount = TypedDict('ModelJobsCount', {
    'count': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelJobsSearchResponseDoc = TypedDict('ModelJobsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobsCompanySearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobsCompanySearchResponse = TypedDict('ModelJobsCompanySearchResponse', {
    'count': NotRequired[int],
    'found': NotRequired[list[ModelJobsProviderHit]],
    'slug': NotRequired[str],
}, total=False)

ModelJobsProviderHit = TypedDict('ModelJobsProviderHit', {
    'board_url': NotRequired[str],
    'company': NotRequired[str],
    'provider': NotRequired[str],
    'total_open_roles': NotRequired[int],
}, total=False)

ModelJobroomFiltersResponseDoc = TypedDict('ModelJobroomFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobroomFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobroomFiltersResponse = TypedDict('ModelJobroomFiltersResponse', {
    'cantons': NotRequired[list[ModelJobroomCanton]],
    'contract_types': NotRequired[list[ModelJobroomFilterValue]],
    'default_online_since': NotRequired[int],
    'default_page_size': NotRequired[int],
    'distance': NotRequired[ModelJobroomIntRange],
    'languages': NotRequired[list[ModelJobroomFilterValue]],
    'occupation_code_types': NotRequired[list[ModelJobroomFilterValue]],
    'online_since': NotRequired[ModelJobroomIntRange],
    'page_size': NotRequired[ModelJobroomIntRange],
    'result_window': NotRequired[int],
    'sorts': NotRequired[list[ModelJobroomFilterValue]],
    'workload_steps': NotRequired[list[int]],
}, total=False)

ModelJobroomFilterValue = TypedDict('ModelJobroomFilterValue', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelJobroomIntRange = TypedDict('ModelJobroomIntRange', {
    'max': NotRequired[int],
    'min': NotRequired[int],
}, total=False)

ModelJobroomCanton = TypedDict('ModelJobroomCanton', {
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelJobroomSearchResponseDoc = TypedDict('ModelJobroomSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobroomSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobroomSearchResponse = TypedDict('ModelJobroomSearchResponse', {
    'jobs': NotRequired[list[ModelJobroomJobAdvertisement]],
    'last_page': NotRequired[int],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelJobroomJobAdvertisement = TypedDict('ModelJobroomJobAdvertisement', {
    'approval_date': NotRequired[str],
    'cancellation_code': NotRequired[str],
    'cancellation_date': NotRequired[str],
    'created_time': NotRequired[str],
    'external_reference': NotRequired[str],
    'fingerprint': NotRequired[str],
    'id': NotRequired[str],
    'job_center_code': NotRequired[str],
    'job_center_user_id': NotRequired[str],
    'job_content': NotRequired[ModelJobroomJobContent],
    'owner': NotRequired[dict[str, Any]],
    'publication': NotRequired[ModelJobroomPublication],
    'rejection_code': NotRequired[str],
    'rejection_date': NotRequired[str],
    'rejection_reason': NotRequired[str],
    'report_to_avam': NotRequired[bool],
    'reporting_obligation': NotRequired[bool],
    'reporting_obligation_end_date': NotRequired[str],
    'source_system': NotRequired[str],
    'status': NotRequired[str],
    'stellennummer_avam': NotRequired[str],
    'stellennummer_egov': NotRequired[str],
    'updated_time': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelJobroomPublication = TypedDict('ModelJobroomPublication', {
    'company_anonymous': NotRequired[bool],
    'end_date': NotRequired[str],
    'eures_anonymous': NotRequired[bool],
    'eures_display': NotRequired[bool],
    'public_display': NotRequired[bool],
    'restricted_display': NotRequired[bool],
    'start_date': NotRequired[str],
}, total=False)

ModelJobroomJobContent = TypedDict('ModelJobroomJobContent', {
    'apply_channel': NotRequired[ModelJobroomApplyChannel],
    'company': NotRequired[ModelJobroomCompany],
    'employment': NotRequired[ModelJobroomEmployment],
    'external_url': NotRequired[str],
    'job_descriptions': NotRequired[list[ModelJobroomJobDescription]],
    'language_skills': NotRequired[list[ModelJobroomLanguageSkill]],
    'location': NotRequired[ModelJobroomLocation],
    'number_of_jobs': NotRequired[str],
    'occupations': NotRequired[list[ModelJobroomOccupation]],
    'public_contact': NotRequired[ModelJobroomPublicContact],
}, total=False)

ModelJobroomPublicContact = TypedDict('ModelJobroomPublicContact', {
    'email': NotRequired[str],
    'first_name': NotRequired[str],
    'last_name': NotRequired[str],
    'phone': NotRequired[str],
    'salutation': NotRequired[str],
}, total=False)

ModelJobroomOccupation = TypedDict('ModelJobroomOccupation', {
    'avam_occupation_code': NotRequired[str],
    'education_code': NotRequired[str],
    'qualification_code': NotRequired[str],
    'work_experience': NotRequired[str],
}, total=False)

ModelJobroomLocation = TypedDict('ModelJobroomLocation', {
    'canton_code': NotRequired[str],
    'city': NotRequired[str],
    'communal_code': NotRequired[str],
    'coordinates': NotRequired[ModelJobroomCoordinates],
    'country_iso_code': NotRequired[str],
    'id': NotRequired[str],
    'postal_code': NotRequired[str],
    'region_code': NotRequired[str],
    'remarks': NotRequired[str],
}, total=False)

ModelJobroomCoordinates = TypedDict('ModelJobroomCoordinates', {
    'lat': NotRequired[str],
    'lon': NotRequired[str],
}, total=False)

ModelJobroomLanguageSkill = TypedDict('ModelJobroomLanguageSkill', {
    'language_iso_code': NotRequired[str],
    'spoken_level': NotRequired[str],
    'written_level': NotRequired[str],
}, total=False)

ModelJobroomJobDescription = TypedDict('ModelJobroomJobDescription', {
    'description': NotRequired[str],
    'language_iso_code': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelJobroomEmployment = TypedDict('ModelJobroomEmployment', {
    'end_date': NotRequired[str],
    'immediately': NotRequired[bool],
    'permanent': NotRequired[bool],
    'short_employment': NotRequired[bool],
    'start_date': NotRequired[str],
    'work_forms': NotRequired[list[str]],
    'workload_percentage_max': NotRequired[str],
    'workload_percentage_min': NotRequired[str],
}, total=False)

ModelJobroomCompany = TypedDict('ModelJobroomCompany', {
    'city': NotRequired[str],
    'country_iso_code': NotRequired[str],
    'email': NotRequired[str],
    'house_number': NotRequired[str],
    'name': NotRequired[str],
    'phone': NotRequired[str],
    'post_office_box_city': NotRequired[str],
    'post_office_box_number': NotRequired[str],
    'post_office_box_postal_code': NotRequired[str],
    'postal_code': NotRequired[str],
    'street': NotRequired[str],
    'surrogate': NotRequired[bool],
    'website': NotRequired[str],
}, total=False)

ModelJobroomApplyChannel = TypedDict('ModelJobroomApplyChannel', {
    'additional_info': NotRequired[str],
    'email_address': NotRequired[str],
    'form_url': NotRequired[str],
    'phone_number': NotRequired[str],
    'post_address': NotRequired[ModelJobroomPostAddress],
    'raw_post_address': NotRequired[str],
}, total=False)

ModelJobroomPostAddress = TypedDict('ModelJobroomPostAddress', {
    'city': NotRequired[str],
    'country_iso_code': NotRequired[str],
    'house_number': NotRequired[str],
    'name': NotRequired[str],
    'post_office_box_city': NotRequired[str],
    'post_office_box_number': NotRequired[str],
    'post_office_box_postal_code': NotRequired[str],
    'postal_code': NotRequired[str],
    'street': NotRequired[str],
}, total=False)

ModelJobroomOccupationsResponseDoc = TypedDict('ModelJobroomOccupationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobroomOccupationSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobroomOccupationSuggestResponse = TypedDict('ModelJobroomOccupationSuggestResponse', {
    'classifications': NotRequired[list[ModelJobroomOccupationLabel]],
    'lang': NotRequired[str],
    'occupations': NotRequired[list[ModelJobroomOccupationLabel]],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'types': NotRequired[list[str]],
}, total=False)

ModelJobroomOccupationLabel = TypedDict('ModelJobroomOccupationLabel', {
    'classifier': NotRequired[str],
    'code': NotRequired[str],
    'id': NotRequired[str],
    'label': NotRequired[str],
    'language': NotRequired[str],
    'mappings': NotRequired[dict[str, str]],
    'search_value': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelJobroomOccupationLabelsResponseDoc = TypedDict('ModelJobroomOccupationLabelsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobroomOccupationLabelsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobroomOccupationLabelsResponse = TypedDict('ModelJobroomOccupationLabelsResponse', {
    'code': NotRequired[str],
    'default': NotRequired[str],
    'found': NotRequired[bool],
    'labels': NotRequired[dict[str, str]],
    'lang': NotRequired[str],
    'source_url': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelJobroomLocalitiesResponseDoc = TypedDict('ModelJobroomLocalitiesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobroomLocalitySuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobroomLocalitySuggestResponse = TypedDict('ModelJobroomLocalitySuggestResponse', {
    'cantons': NotRequired[list[ModelJobroomCanton]],
    'localities': NotRequired[list[ModelJobroomLocality]],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelJobroomLocality = TypedDict('ModelJobroomLocality', {
    'canton_code': NotRequired[str],
    'city': NotRequired[str],
    'communal_code': NotRequired[int],
    'geo_point': NotRequired[ModelJobroomGeoPoint],
    'id': NotRequired[str],
    'region_code': NotRequired[str],
    'zip_code': NotRequired[str],
}, total=False)

ModelJobroomGeoPoint = TypedDict('ModelJobroomGeoPoint', {
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

ModelJobroomJobResponseDoc = TypedDict('ModelJobroomJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobroomJobAdvertisement],
    'msg': NotRequired[str],
}, total=False)

ModelJobbankFacetsResponseDoc = TypedDict('ModelJobbankFacetsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobbankFacetsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobbankFacetsResponse = TypedDict('ModelJobbankFacetsResponse', {
    'groups': NotRequired[list[ModelJobbankFacetGroup]],
    'interpretation': NotRequired[ModelJobbankInterpretation],
    'lang': NotRequired[str],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelJobbankInterpretation = TypedDict('ModelJobbankInterpretation', {
    'alternate_query_string': NotRequired[str],
    'alternate_terms': NotRequired[list[str]],
    'employer_keywords': NotRequired[list[str]],
    'query_string': NotRequired[str],
    'solr_query': NotRequired[str],
}, total=False)

ModelJobbankFacetGroup = TypedDict('ModelJobbankFacetGroup', {
    'name': NotRequired[str],
    'values': NotRequired[list[ModelJobbankFacetValue]],
}, total=False)

ModelJobbankFacetValue = TypedDict('ModelJobbankFacetValue', {
    'count': NotRequired[int],
    'filterable': NotRequired[bool],
    'key': NotRequired[str],
    'label': NotRequired[str],
    'param': NotRequired[str],
    'query_string': NotRequired[str],
    'selected': NotRequired[bool],
    'upstream_value': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelJobbankSearchResponseDoc = TypedDict('ModelJobbankSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobbankSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobbankSearchResponse = TypedDict('ModelJobbankSearchResponse', {
    'did_you_mean': NotRequired[ModelJobbankAlternative],
    'jobs': NotRequired[list[ModelJobbankJob]],
    'lang': NotRequired[str],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'query_string': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelJobbankJob = TypedDict('ModelJobbankJob', {
    'date': NotRequired[str],
    'employer': NotRequired[str],
    'flags': NotRequired[list[str]],
    'id': NotRequired[str],
    'job_number': NotRequired[str],
    'location': NotRequired[str],
    'salary': NotRequired[str],
    'source': NotRequired[str],
    'source_id': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelJobbankAlternative = TypedDict('ModelJobbankAlternative', {
    'query_string': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelJobbankLocationsResponseDoc = TypedDict('ModelJobbankLocationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobbankLocationSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobbankLocationSuggestResponse = TypedDict('ModelJobbankLocationSuggestResponse', {
    'lang': NotRequired[str],
    'locations': NotRequired[list[ModelJobbankLocation]],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelJobbankLocation = TypedDict('ModelJobbankLocation', {
    'city_id': NotRequired[str],
    'doc_id': NotRequired[str],
    'doc_type': NotRequired[str],
    'latitude': NotRequired[float],
    'lmi_geo_area_code': NotRequired[str],
    'longitude': NotRequired[float],
    'mother_city': NotRequired[bool],
    'name': NotRequired[str],
    'postal_code_count': NotRequired[int],
    'province_code': NotRequired[str],
    'province_id': NotRequired[str],
    'province_name': NotRequired[str],
}, total=False)

ModelJobbankHowToApplyResponseDoc = TypedDict('ModelJobbankHowToApplyResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobbankHowToApply],
    'msg': NotRequired[str],
}, total=False)

ModelJobbankHowToApply = TypedDict('ModelJobbankHowToApply', {
    'advertised_until': NotRequired[str],
    'id': NotRequired[str],
    'lang': NotRequired[str],
    'methods': NotRequired[list[ModelJobbankApplyMethod]],
    'must_include': NotRequired[list[str]],
    'notes': NotRequired[list[str]],
    'required_later': NotRequired[list[str]],
    'screening_questions': NotRequired[list[str]],
    'url': NotRequired[str],
}, total=False)

ModelJobbankApplyMethod = TypedDict('ModelJobbankApplyMethod', {
    'address': NotRequired[list[str]],
    'email': NotRequired[str],
    'fax': NotRequired[str],
    'hours': NotRequired[str],
    'label': NotRequired[str],
    'method': NotRequired[str],
    'phone': NotRequired[str],
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelJobbankTitlesResponseDoc = TypedDict('ModelJobbankTitlesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobbankJobTitleSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelJobbankJobTitleSuggestResponse = TypedDict('ModelJobbankJobTitleSuggestResponse', {
    'lang': NotRequired[str],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'titles': NotRequired[list[ModelJobbankJobTitle]],
    'total': NotRequired[int],
}, total=False)

ModelJobbankJobTitle = TypedDict('ModelJobbankJobTitle', {
    'concordance_id': NotRequired[str],
    'english_title': NotRequired[str],
    'english_title_id': NotRequired[str],
    'example_indicator': NotRequired[str],
    'french_title': NotRequired[str],
    'french_title_id': NotRequired[str],
    'jtt_indicator': NotRequired[str],
    'noc21_code': NotRequired[str],
    'noc_code': NotRequired[str],
    'title': NotRequired[str],
    'title_type_id': NotRequired[str],
    'variants': NotRequired[list[str]],
}, total=False)

ModelJobbankJobResponseDoc = TypedDict('ModelJobbankJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelJobbankJobDetail],
    'msg': NotRequired[str],
}, total=False)

ModelJobbankJobDetail = TypedDict('ModelJobbankJobDetail', {
    'advertised_until': NotRequired[str],
    'benefits': NotRequired[str],
    'date_posted': NotRequired[str],
    'description': NotRequired[str],
    'employer': NotRequired[str],
    'employment_terms': NotRequired[list[str]],
    'external_url': NotRequired[str],
    'how_to_apply_available': NotRequired[bool],
    'id': NotRequired[str],
    'job_number': NotRequired[str],
    'lang': NotRequired[str],
    'location': NotRequired[ModelJobbankAddress],
    'locations': NotRequired[list[str]],
    'notices': NotRequired[list[str]],
    'requirements': NotRequired[list[ModelJobbankRequirementSection]],
    'salary': NotRequired[ModelJobbankSalary],
    'schedule': NotRequired[list[str]],
    'source': NotRequired[str],
    'source_id': NotRequired[str],
    'start_date': NotRequired[str],
    'summary': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'vacancies': NotRequired[str],
    'who_can_apply': NotRequired[list[str]],
    'work_location': NotRequired[str],
}, total=False)

ModelJobbankSalary = TypedDict('ModelJobbankSalary', {
    'currency': NotRequired[str],
    'max': NotRequired[float],
    'min': NotRequired[float],
    'text': NotRequired[str],
    'unit': NotRequired[str],
    'work_hours': NotRequired[str],
}, total=False)

ModelJobbankRequirementSection = TypedDict('ModelJobbankRequirementSection', {
    'heading': NotRequired[str],
    'items': NotRequired[list[ModelJobbankRequirementItem]],
}, total=False)

ModelJobbankRequirementItem = TypedDict('ModelJobbankRequirementItem', {
    'label': NotRequired[str],
    'values': NotRequired[list[str]],
}, total=False)

ModelJobbankAddress = TypedDict('ModelJobbankAddress', {
    'locality': NotRequired[str],
    'postal_code': NotRequired[str],
    'region': NotRequired[str],
    'street': NotRequired[str],
}, total=False)

ModelIskurSearchResponseDoc = TypedDict('ModelIskurSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIskurSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIskurSearchResponse = TypedDict('ModelIskurSearchResponse', {
    'count': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'results': NotRequired[list[ModelIskurJobSummary]],
    'sort': NotRequired[str],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelIskurJobSummary = TypedDict('ModelIskurJobSummary', {
    'application_scope': NotRequired[str],
    'deadline': NotRequired[str],
    'deadline_iso': NotRequired[str],
    'disability_quota': NotRequired[bool],
    'district': NotRequired[str],
    'employer_name': NotRequired[str],
    'employer_name_hidden': NotRequired[bool],
    'employer_type': NotRequired[str],
    'occupations': NotRequired[str],
    'open_positions': NotRequired[int],
    'posting_no': NotRequired[str],
    'province': NotRequired[str],
    'share': NotRequired[dict[str, str]],
    'time_left': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'work_period': NotRequired[str],
    'work_place': NotRequired[str],
    'work_type': NotRequired[str],
}, total=False)

ModelIskurOccupationsResponseDoc = TypedDict('ModelIskurOccupationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIskurOccupationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIskurOccupationsResponse = TypedDict('ModelIskurOccupationsResponse', {
    'count': NotRequired[int],
    'occupations': NotRequired[list[ModelIskurOccupation]],
    'query': NotRequired[str],
}, total=False)

ModelIskurOccupation = TypedDict('ModelIskurOccupation', {
    'code': NotRequired[str],
    'name': NotRequired[str],
    'specialty_code': NotRequired[str],
}, total=False)

ModelIskurJobResponseDoc = TypedDict('ModelIskurJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIskurJob],
    'msg': NotRequired[str],
}, total=False)

ModelIskurJob = TypedDict('ModelIskurJob', {
    'description': NotRequired[ModelIskurText],
    'education_maximum': NotRequired[str],
    'education_minimum': NotRequired[str],
    'fields': NotRequired[list[ModelIskurField]],
    'manual_conditions': NotRequired[ModelIskurText],
    'notice': NotRequired[str],
    'occupations': NotRequired[list[ModelIskurJobOccupation]],
    'personal_status': NotRequired[str],
    'posting_no': NotRequired[str],
    'qualifications': NotRequired[ModelIskurText],
    'special_conditions': NotRequired[ModelIskurText],
    'url': NotRequired[str],
}, total=False)

ModelIskurText = TypedDict('ModelIskurText', {
    'html': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelIskurJobOccupation = TypedDict('ModelIskurJobOccupation', {
    'experience_months': NotRequired[str],
    'experience_years': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelIskurField = TypedDict('ModelIskurField', {
    'label': NotRequired[str],
    'section': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelIskurFiltersResponseDoc = TypedDict('ModelIskurFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIskurFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIskurFiltersResponse = TypedDict('ModelIskurFiltersResponse', {
    'countries': NotRequired[list[ModelIskurOption]],
    'education': NotRequired[list[ModelIskurOption]],
    'employer_types': NotRequired[list[ModelIskurOption]],
    'page_size': NotRequired[int],
    'posted_within': NotRequired[list[ModelIskurOption]],
    'provinces': NotRequired[list[ModelIskurOption]],
    'sorts': NotRequired[list[ModelIskurOption]],
    'work_locations': NotRequired[list[ModelIskurOption]],
    'work_types': NotRequired[list[ModelIskurOption]],
}, total=False)

ModelIskurOption = TypedDict('ModelIskurOption', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelIskurDistrictsResponseDoc = TypedDict('ModelIskurDistrictsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIskurDistrictsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIskurDistrictsResponse = TypedDict('ModelIskurDistrictsResponse', {
    'count': NotRequired[int],
    'districts': NotRequired[list[ModelIskurDistrict]],
    'province': NotRequired[str],
    'province_name': NotRequired[str],
}, total=False)

ModelIskurDistrict = TypedDict('ModelIskurDistrict', {
    'code': NotRequired[str],
    'name': NotRequired[str],
    'official_code': NotRequired[str],
    'province_code': NotRequired[str],
}, total=False)

ModelIndeedSearchResponseDoc = TypedDict('ModelIndeedSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIndeedSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIndeedSearchResponse = TypedDict('ModelIndeedSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'jobs': NotRequired[list[ModelIndeedJobCard]],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelIndeedJobCard = TypedDict('ModelIndeedJobCard', {
    'city': NotRequired[str],
    'company': NotRequired[str],
    'company_rating': NotRequired[float],
    'company_review_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'indeed_applyable': NotRequired[bool],
    'job_key': NotRequired[str],
    'job_types': NotRequired[list[str]],
    'location': NotRequired[str],
    'new_job': NotRequired[bool],
    'postal_code': NotRequired[str],
    'posted_at': NotRequired[str],
    'posted_relative': NotRequired[str],
    'remote': NotRequired[bool],
    'salary_currency': NotRequired[str],
    'salary_max': NotRequired[float],
    'salary_min': NotRequired[float],
    'salary_period': NotRequired[str],
    'salary_text': NotRequired[str],
    'snippet': NotRequired[str],
    'sponsored': NotRequired[bool],
    'state': NotRequired[str],
    'title': NotRequired[str],
    'urgently_hiring': NotRequired[bool],
    'url': NotRequired[str],
}, total=False)

ModelIndeedLocationSuggestResponseDoc = TypedDict('ModelIndeedLocationSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIndeedLocationSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIndeedLocationSuggestResponse = TypedDict('ModelIndeedLocationSuggestResponse', {
    'query': NotRequired[str],
    'suggestions': NotRequired[list[ModelIndeedLocationSuggestion]],
}, total=False)

ModelIndeedLocationSuggestion = TypedDict('ModelIndeedLocationSuggestion', {
    'name': NotRequired[str],
    'source': NotRequired[str],
}, total=False)

ModelIndeedJobResponseDoc = TypedDict('ModelIndeedJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIndeedJob],
    'msg': NotRequired[str],
}, total=False)

ModelIndeedJob = TypedDict('ModelIndeedJob', {
    'benefits': NotRequired[list[str]],
    'city': NotRequired[str],
    'company': NotRequired[str],
    'company_rating': NotRequired[float],
    'company_review_count': NotRequired[int],
    'company_url': NotRequired[str],
    'country': NotRequired[str],
    'description_html': NotRequired[str],
    'description_text': NotRequired[str],
    'direct_apply': NotRequired[bool],
    'employment_type': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'job_key': NotRequired[str],
    'location': NotRequired[str],
    'postal_code': NotRequired[str],
    'posted_at': NotRequired[str],
    'remote': NotRequired[bool],
    'salary_currency': NotRequired[str],
    'salary_max': NotRequired[float],
    'salary_min': NotRequired[float],
    'salary_period': NotRequired[str],
    'salary_text': NotRequired[str],
    'state': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'valid_through': NotRequired[str],
}, total=False)

ModelIndeedCountriesResponseDoc = TypedDict('ModelIndeedCountriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIndeedCountriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIndeedCountriesResponse = TypedDict('ModelIndeedCountriesResponse', {
    'countries': NotRequired[list[ModelIndeedSite]],
    'default_country': NotRequired[str],
}, total=False)

ModelIndeedSite = TypedDict('ModelIndeedSite', {
    'country': NotRequired[str],
    'default_locale': NotRequired[str],
    'host': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelIbmjobsSearchResponseDoc = TypedDict('ModelIbmjobsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIbmjobsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIbmjobsSearchResponse = TypedDict('ModelIbmjobsSearchResponse', {
    'country': NotRequired[list[str]],
    'experience_level': NotRequired[list[str]],
    'jobs': NotRequired[list[ModelIbmjobsIbmjob]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'team': NotRequired[list[str]],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
    'work_arrangement': NotRequired[list[str]],
}, total=False)

ModelIbmjobsIbmjob = TypedDict('ModelIbmjobsIbmjob', {
    'cities': NotRequired[list[str]],
    'country': NotRequired[str],
    'description': NotRequired[str],
    'effective_date': NotRequired[str],
    'experience_level': NotRequired[str],
    'expiration_date': NotRequired[str],
    'id': NotRequired[str],
    'legal_entity': NotRequired[str],
    'location': NotRequired[str],
    'posted_date': NotRequired[str],
    'skills': NotRequired[list[str]],
    'summary': NotRequired[str],
    'team': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'work_arrangement': NotRequired[str],
}, total=False)

ModelIbmjobsJobResponseDoc = TypedDict('ModelIbmjobsJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIbmjobsIbmjob],
    'msg': NotRequired[str],
}, total=False)

ModelIbmjobsFiltersResponseDoc = TypedDict('ModelIbmjobsFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelIbmjobsFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelIbmjobsFiltersResponse = TypedDict('ModelIbmjobsFiltersResponse', {
    'countries': NotRequired[list[ModelIbmjobsFilterValue]],
    'experience_levels': NotRequired[list[ModelIbmjobsFilterValue]],
    'sorts': NotRequired[list[str]],
    'source_url': NotRequired[str],
    'teams': NotRequired[list[ModelIbmjobsFilterValue]],
    'total': NotRequired[int],
    'unspecified_work_arrangement': NotRequired[int],
    'work_arrangements': NotRequired[list[ModelIbmjobsFilterValue]],
}, total=False)

ModelIbmjobsFilterValue = TypedDict('ModelIbmjobsFilterValue', {
    'count': NotRequired[int],
    'value': NotRequired[str],
}, total=False)

ModelHkiesSearchResponseDoc = TypedDict('ModelHkiesSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHkiesSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHkiesSearchResponse = TypedDict('ModelHkiesSearchResponse', {
    'count': NotRequired[int],
    'from': NotRequired[int],
    'jobs': NotRequired[list[ModelHkiesJobSummary]],
    'lang': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'to': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelHkiesJobSummary = TypedDict('ModelHkiesJobSummary', {
    'education': NotRequired[str],
    'experience': NotRequired[str],
    'location': NotRequired[str],
    'order_no': NotRequired[str],
    'posted_date': NotRequired[str],
    'rank': NotRequired[int],
    'salary': NotRequired[str],
    'title': NotRequired[str],
    'token': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHkiesJobTitlesResponseDoc = TypedDict('ModelHkiesJobTitlesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHkiesJobTitlesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHkiesJobTitlesResponse = TypedDict('ModelHkiesJobTitlesResponse', {
    'count': NotRequired[int],
    'job_titles': NotRequired[list[ModelHkiesOption]],
    'job_type': NotRequired[str],
    'lang': NotRequired[str],
}, total=False)

ModelHkiesOption = TypedDict('ModelHkiesOption', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelHkiesJobResponseDoc = TypedDict('ModelHkiesJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHkiesJob],
    'msg': NotRequired[str],
}, total=False)

ModelHkiesJob = TypedDict('ModelHkiesJob', {
    'application_information': NotRequired[str],
    'apply_online_url': NotRequired[str],
    'district': NotRequired[str],
    'employer': NotRequired[str],
    'employment_terms': NotRequired[str],
    'industry': NotRequired[str],
    'lang': NotRequired[str],
    'logo_url': NotRequired[str],
    'online_application': NotRequired[bool],
    'order_no': NotRequired[str],
    'order_no_suffix': NotRequired[str],
    'order_no_text': NotRequired[str],
    'posted_date': NotRequired[str],
    'remarks': NotRequired[str],
    'requirements': NotRequired[str],
    'responsibilities': NotRequired[str],
    'title': NotRequired[str],
    'token': NotRequired[str],
    'url': NotRequired[str],
    'vacancies': NotRequired[int],
    'vacancies_text': NotRequired[str],
}, total=False)

ModelHkiesFiltersResponseDoc = TypedDict('ModelHkiesFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHkiesFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHkiesFiltersResponse = TypedDict('ModelHkiesFiltersResponse', {
    'filters': NotRequired[list[ModelHkiesFilter]],
    'lang': NotRequired[str],
    'languages': NotRequired[list[ModelHkiesCode]],
    'limits': NotRequired[ModelHkiesLimits],
    'salary_options': NotRequired[list[ModelHkiesSalaryOptions]],
}, total=False)

ModelHkiesSalaryOptions = TypedDict('ModelHkiesSalaryOptions', {
    'from': NotRequired[list[int]],
    'pay_term': NotRequired[str],
    'to': NotRequired[list[int]],
}, total=False)

ModelHkiesLimits = TypedDict('ModelHkiesLimits', {
    'max_districts': NotRequired[int],
    'max_job_titles': NotRequired[int],
    'max_keyword_chars': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

ModelHkiesCode = TypedDict('ModelHkiesCode', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelHkiesFilter = TypedDict('ModelHkiesFilter', {
    'field': NotRequired[str],
    'multiple': NotRequired[bool],
    'options': NotRequired[list[ModelHkiesOption]],
    'param': NotRequired[str],
}, total=False)

ModelHelloworkSearchResponseDoc = TypedDict('ModelHelloworkSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHelloworkSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHelloworkSearchResponse = TypedDict('ModelHelloworkSearchResponse', {
    'from': NotRequired[int],
    'messages': NotRequired[list[str]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'results': NotRequired[list[ModelHelloworkJobSummary]],
    'sort': NotRequired[str],
    'to': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelHelloworkJobSummary = TypedDict('ModelHelloworkJobSummary', {
    'category_code': NotRequired[str],
    'disclosure_scope': NotRequired[str],
    'employer_name': NotRequired[str],
    'fields': NotRequired[list[ModelHelloworkField]],
    'has_images': NotRequired[bool],
    'holidays': NotRequired[str],
    'job_description': NotRequired[str],
    'job_id': NotRequired[str],
    'job_number': NotRequired[str],
    'job_sheet_url': NotRequired[str],
    'job_title': NotRequired[str],
    'labels': NotRequired[list[str]],
    'location': NotRequired[str],
    'new': NotRequired[bool],
    'occupation_guide_url': NotRequired[str],
    'openings': NotRequired[str],
    'received_date': NotRequired[str],
    'referral_deadline': NotRequired[str],
    'tags': NotRequired[list[str]],
    'url': NotRequired[str],
    'wage': NotRequired[str],
    'work_location': NotRequired[str],
    'working_hours': NotRequired[str],
}, total=False)

ModelHelloworkField = TypedDict('ModelHelloworkField', {
    'key': NotRequired[str],
    'label': NotRequired[str],
    'section': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelHelloworkJobResponseDoc = TypedDict('ModelHelloworkJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHelloworkJob],
    'msg': NotRequired[str],
}, total=False)

ModelHelloworkJob = TypedDict('ModelHelloworkJob', {
    'annual_holidays': NotRequired[str],
    'base_wage': NotRequired[str],
    'category': NotRequired[str],
    'contact_department': NotRequired[str],
    'contact_email': NotRequired[str],
    'contact_fax': NotRequired[str],
    'contact_name': NotRequired[str],
    'contact_phone': NotRequired[str],
    'corporate_number': NotRequired[str],
    'employer_address': NotRequired[str],
    'employer_name': NotRequired[str],
    'employer_name_kana': NotRequired[str],
    'employer_website': NotRequired[str],
    'employment_type': NotRequired[str],
    'fields': NotRequired[list[ModelHelloworkField]],
    'hello_work_office': NotRequired[str],
    'holidays': NotRequired[str],
    'industry': NotRequired[str],
    'insurance': NotRequired[str],
    'job_description': NotRequired[str],
    'job_id': NotRequired[str],
    'job_number': NotRequired[str],
    'job_sheet_url': NotRequired[str],
    'job_title': NotRequired[str],
    'nearest_station': NotRequired[str],
    'occupation_guide_url': NotRequired[str],
    'office_number': NotRequired[str],
    'openings': NotRequired[str],
    'pr_logos': NotRequired[list[str]],
    'received_date': NotRequired[str],
    'referral_deadline': NotRequired[str],
    'representative': NotRequired[str],
    'tags': NotRequired[list[str]],
    'url': NotRequired[str],
    'wage': NotRequired[str],
    'work_location': NotRequired[str],
    'work_postal_code': NotRequired[str],
    'working_hours': NotRequired[str],
}, total=False)

ModelHelloworkFiltersResponseDoc = TypedDict('ModelHelloworkFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHelloworkFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHelloworkFiltersResponse = TypedDict('ModelHelloworkFiltersResponse', {
    'code_types': NotRequired[list[str]],
    'features': NotRequired[list[ModelHelloworkFeature]],
    'page_sizes': NotRequired[list[int]],
    'params': NotRequired[list[ModelHelloworkFilterParam]],
    'pr_logos': NotRequired[list[ModelHelloworkPrlogo]],
    'retirement_age_min_values': NotRequired[list[int]],
}, total=False)

ModelHelloworkPrlogo = TypedDict('ModelHelloworkPrlogo', {
    'code': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelHelloworkFilterParam = TypedDict('ModelHelloworkFilterParam', {
    'form_field': NotRequired[str],
    'param': NotRequired[str],
    'values': NotRequired[list[ModelHelloworkFilterValue]],
}, total=False)

ModelHelloworkFilterValue = TypedDict('ModelHelloworkFilterValue', {
    'code': NotRequired[str],
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelHelloworkFeature = TypedDict('ModelHelloworkFeature', {
    'categories': NotRequired[list[str]],
    'code': NotRequired[str],
    'items': NotRequired[list[ModelHelloworkFeatureItem]],
    'label': NotRequired[str],
}, total=False)

ModelHelloworkFeatureItem = TypedDict('ModelHelloworkFeatureItem', {
    'code': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelHelloworkCodesResponseDoc = TypedDict('ModelHelloworkCodesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHelloworkCodesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHelloworkCodesResponse = TypedDict('ModelHelloworkCodesResponse', {
    'codes': NotRequired[list[ModelHelloworkCode]],
    'parent': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelHelloworkCode = TypedDict('ModelHelloworkCode', {
    'code': NotRequired[str],
    'label': NotRequired[str],
    'level': NotRequired[int],
    'parent': NotRequired[str],
    'search_param': NotRequired[str],
    'selectable': NotRequired[bool],
}, total=False)

ModelGooglejobsSearchResponseDoc = TypedDict('ModelGooglejobsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGooglejobsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGooglejobsSearchResponse = TypedDict('ModelGooglejobsSearchResponse', {
    'jobs': NotRequired[list[ModelGooglejobsGoogleJob]],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelGooglejobsGoogleJob = TypedDict('ModelGooglejobsGoogleJob', {
    'apply_url': NotRequired[str],
    'company': NotRequired[str],
    'country': NotRequired[str],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'location': NotRequired[str],
    'locations': NotRequired[list[str]],
    'minimum_qualifications': NotRequired[str],
    'posted_at': NotRequired[str],
    'preferred_qualifications': NotRequired[str],
    'responsibilities': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelGooglejobsJobResponseDoc = TypedDict('ModelGooglejobsJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGooglejobsGoogleJob],
    'msg': NotRequired[str],
}, total=False)

ModelFindajobSearchResponseDoc = TypedDict('ModelFindajobSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFindajobSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFindajobSearchResponse = TypedDict('ModelFindajobSearchResponse', {
    'heading': NotRequired[str],
    'last_page': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'results': NotRequired[list[ModelFindajobJobSummary]],
    'search_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelFindajobJobSummary = TypedDict('ModelFindajobJobSummary', {
    'added_on': NotRequired[str],
    'description': NotRequired[str],
    'disability_confident': NotRequired[bool],
    'employer': NotRequired[str],
    'id': NotRequired[str],
    'job_base': NotRequired[str],
    'job_pattern': NotRequired[str],
    'job_type': NotRequired[str],
    'location': NotRequired[str],
    'salary': NotRequired[str],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelFindajobLocationsResponseDoc = TypedDict('ModelFindajobLocationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFindajobLocationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFindajobLocationsResponse = TypedDict('ModelFindajobLocationsResponse', {
    'q': NotRequired[str],
    'results': NotRequired[list[ModelFindajobPlace]],
}, total=False)

ModelFindajobPlace = TypedDict('ModelFindajobPlace', {
    'country': NotRequired[str],
    'county': NotRequired[str],
    'geometry': NotRequired[ModelFindajobGeometry],
    'id': NotRequired[str],
    'latitude': NotRequired[float],
    'local_type': NotRequired[str],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

ModelFindajobGeometry = TypedDict('ModelFindajobGeometry', {
    'raw_geo_json': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelFindajobJobResponseDoc = TypedDict('ModelFindajobJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFindajobJob],
    'msg': NotRequired[str],
}, total=False)

ModelFindajobJob = TypedDict('ModelFindajobJob', {
    'address': NotRequired[ModelFindajobAddress],
    'apply_email': NotRequired[str],
    'apply_method': NotRequired[str],
    'apply_phone_number': NotRequired[str],
    'apply_url': NotRequired[str],
    'closing_date': NotRequired[str],
    'company_name': NotRequired[str],
    'contact_email': NotRequired[str],
    'contact_name': NotRequired[str],
    'contact_phone_number': NotRequired[str],
    'dc_level': NotRequired[str],
    'description': NotRequired[str],
    'description_html': NotRequired[str],
    'hours_per_week': NotRequired[float],
    'how_to_apply': NotRequired[str],
    'hybrid_working_pattern': NotRequired[str],
    'id': NotRequired[str],
    'job_base': NotRequired[str],
    'job_pattern': NotRequired[str],
    'job_source': NotRequired[str],
    'job_type': NotRequired[str],
    'made_live_time': NotRequired[str],
    'operating_area': NotRequired[ModelFindajobPlace],
    'position': NotRequired[ModelFindajobCoordinates],
    'salary': NotRequired[ModelFindajobSalary],
    'skills_needed': NotRequired[str],
    'source_url': NotRequired[str],
    'status': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelFindajobSalary = TypedDict('ModelFindajobSalary', {
    'frequency': NotRequired[str],
    'max': NotRequired[float],
    'min': NotRequired[float],
    'national_minimum_wage': NotRequired[bool],
    'text': NotRequired[str],
}, total=False)

ModelFindajobCoordinates = TypedDict('ModelFindajobCoordinates', {
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

ModelFindajobAddress = TypedDict('ModelFindajobAddress', {
    'address_line1': NotRequired[str],
    'address_line2': NotRequired[str],
    'county': NotRequired[str],
    'postcode': NotRequired[str],
    'town': NotRequired[str],
}, total=False)

ModelFindajobFiltersResponseDoc = TypedDict('ModelFindajobFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFindajobFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFindajobFiltersResponse = TypedDict('ModelFindajobFiltersResponse', {
    'groups': NotRequired[list[ModelFindajobFilterGroup]],
    'total': NotRequired[int],
}, total=False)

ModelFindajobFilterGroup = TypedDict('ModelFindajobFilterGroup', {
    'label': NotRequired[str],
    'multiple': NotRequired[bool],
    'param': NotRequired[str],
    'upstream_param': NotRequired[str],
    'values': NotRequired[list[ModelFindajobFilterValue]],
}, total=False)

ModelFindajobFilterValue = TypedDict('ModelFindajobFilterValue', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelEuresStatsResponseDoc = TypedDict('ModelEuresStatsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEuresStatsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEuresStatsResponse = TypedDict('ModelEuresStatsResponse', {
    'items': NotRequired[list[ModelEuresStatsItem]],
    'number_of_jobs': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelEuresStatsItem = TypedDict('ModelEuresStatsItem', {
    'children': NotRequired[list[ModelEuresStatsItem]],
    'code': NotRequired[str],
    'date': NotRequired[str],
    'jobs': NotRequired[int],
    'label': NotRequired[str],
    'posts': NotRequired[int],
}, total=False)

ModelEuresEscoResponseDoc = TypedDict('ModelEuresEscoResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEuresEscoresponse],
    'msg': NotRequired[str],
}, total=False)

ModelEuresEscoresponse = TypedDict('ModelEuresEscoresponse', {
    'language': NotRequired[str],
    'q': NotRequired[str],
    'results': NotRequired[list[ModelEuresEscoconcept]],
}, total=False)

ModelEuresEscoconcept = TypedDict('ModelEuresEscoconcept', {
    'ancestors': NotRequired[list[ModelEuresEscoancestor]],
    'label': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelEuresEscoancestor = TypedDict('ModelEuresEscoancestor', {
    'label': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelEuresSearchResponseDoc = TypedDict('ModelEuresSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEuresSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEuresSearchResponse = TypedDict('ModelEuresSearchResponse', {
    'facets': NotRequired[dict[str, list[ModelEuresFacetEntry]]],
    'last_page': NotRequired[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'results': NotRequired[list[ModelEuresSearchResult]],
    'total': NotRequired[int],
}, total=False)

ModelEuresSearchResult = TypedDict('ModelEuresSearchResult', {
    'available_languages': NotRequired[list[str]],
    'connection_point_id': NotRequired[int],
    'creation_date': NotRequired[str],
    'description': NotRequired[str],
    'employer': NotRequired[ModelEuresEmployer],
    'eures_flag': NotRequired[bool],
    'id': NotRequired[str],
    'job_category_codes': NotRequired[list[str]],
    'last_modification_date': NotRequired[str],
    'locations': NotRequired[dict[str, list[str]]],
    'number_of_posts': NotRequired[int],
    'position_offering_code': NotRequired[str],
    'position_schedule_codes': NotRequired[list[str]],
    'reference': NotRequired[str],
    'score': NotRequired[float],
    'title': NotRequired[str],
    'translation_type': NotRequired[str],
    'translations': NotRequired[dict[str, ModelEuresTranslation]],
    'url': NotRequired[str],
}, total=False)

ModelEuresTranslation = TypedDict('ModelEuresTranslation', {
    'description': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelEuresEmployer = TypedDict('ModelEuresEmployer', {
    'description': NotRequired[str],
    'legal_id': NotRequired[str],
    'name': NotRequired[str],
    'organisation_ownership_type_code': NotRequired[str],
    'organisation_size_code': NotRequired[str],
    'sector_codes': NotRequired[list[str]],
    'website': NotRequired[str],
}, total=False)

ModelEuresFacetEntry = TypedDict('ModelEuresFacetEntry', {
    'children': NotRequired[list[ModelEuresFacetEntry]],
    'code': NotRequired[str],
    'count': NotRequired[int],
}, total=False)

ModelEuresLocationsResponseDoc = TypedDict('ModelEuresLocationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEuresLocationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEuresLocationsResponse = TypedDict('ModelEuresLocationsResponse', {
    'countries': NotRequired[list[ModelEuresLocationValue]],
    'total': NotRequired[int],
}, total=False)

ModelEuresLocationValue = TypedDict('ModelEuresLocationValue', {
    'code': NotRequired[str],
    'count': NotRequired[int],
    'label': NotRequired[str],
    'nuts_code': NotRequired[str],
    'nuts_level': NotRequired[int],
    'regions': NotRequired[list[ModelEuresLocationValue]],
}, total=False)

ModelEuresJobResponseDoc = TypedDict('ModelEuresJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEuresJob],
    'msg': NotRequired[str],
}, total=False)

ModelEuresJob = TypedDict('ModelEuresJob', {
    'connection_point_id': NotRequired[int],
    'creation_date': NotRequired[str],
    'document_id': NotRequired[str],
    'id': NotRequired[str],
    'last_modification_date': NotRequired[str],
    'preferred_language': NotRequired[str],
    'profiles': NotRequired[list[ModelEuresProfile]],
    'reference': NotRequired[str],
    'source': NotRequired[str],
    'translation': NotRequired[dict[str, Any]],
    'translation_type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelEuresProfile = TypedDict('ModelEuresProfile', {
    'application_instructions': NotRequired[list[str]],
    'description': NotRequired[str],
    'employer': NotRequired[ModelEuresEmployer],
    'employment_period': NotRequired[ModelEuresEmploymentPeriod],
    'eures_flag': NotRequired[bool],
    'immediate_start_indicator': NotRequired[bool],
    'job_category_codes': NotRequired[list[str]],
    'language': NotRequired[str],
    'last_application_date': NotRequired[str],
    'locations': NotRequired[list[ModelEuresLocation]],
    'number_of_posts': NotRequired[int],
    'offered_remuneration_package': NotRequired[ModelEuresRemuneration],
    'person_contacts': NotRequired[list[ModelEuresPersonContact]],
    'position_languages': NotRequired[list[ModelEuresPositionLanguage]],
    'position_offering_code': NotRequired[str],
    'position_schedule_codes': NotRequired[list[str]],
    'remote_work_allowed': NotRequired[bool],
    'required_driving_licenses': NotRequired[list[dict[str, Any]]],
    'required_education_level_code': NotRequired[str],
    'required_experiences': NotRequired[list[ModelEuresExperience]],
    'required_qualification_level_code': NotRequired[str],
    'required_skills': NotRequired[list[str]],
    'required_years_of_experience': NotRequired[float],
    'title': NotRequired[str],
    'travel_preference': NotRequired[dict[str, Any]],
    'working_language_codes': NotRequired[list[str]],
}, total=False)

ModelEuresExperience = TypedDict('ModelEuresExperience', {
    'category_codes': NotRequired[list[str]],
    'description': NotRequired[str],
    'measure': NotRequired[ModelEuresMeasure],
}, total=False)

ModelEuresMeasure = TypedDict('ModelEuresMeasure', {
    'unit_code': NotRequired[str],
    'value': NotRequired[float],
}, total=False)

ModelEuresPositionLanguage = TypedDict('ModelEuresPositionLanguage', {
    'competencies': NotRequired[list[ModelEuresCompetency]],
    'desired_skill_level': NotRequired[str],
    'language_code': NotRequired[str],
    'required_skill_level': NotRequired[str],
    'skills_esco_uri': NotRequired[list[str]],
}, total=False)

ModelEuresCompetency = TypedDict('ModelEuresCompetency', {
    'code': NotRequired[str],
    'score': NotRequired[str],
}, total=False)

ModelEuresPersonContact = TypedDict('ModelEuresPersonContact', {
    'communications': NotRequired[ModelEuresCommunications],
    'family_name': NotRequired[str],
    'given_name': NotRequired[str],
}, total=False)

ModelEuresCommunications = TypedDict('ModelEuresCommunications', {
    'addresses': NotRequired[list[ModelEuresLocation]],
    'emails': NotRequired[list[str]],
    'fax_numbers': NotRequired[list[ModelEuresPhone]],
    'mobile_telephone_numbers': NotRequired[list[ModelEuresPhone]],
    'telephone_instant_messages': NotRequired[list[dict[str, Any]]],
    'telephone_numbers': NotRequired[list[ModelEuresPhone]],
    'web_instant_messages': NotRequired[list[dict[str, Any]]],
    'web_profiles': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelEuresPhone = TypedDict('ModelEuresPhone', {
    'area_dialing': NotRequired[str],
    'country_dialing': NotRequired[str],
    'dial_number': NotRequired[str],
}, total=False)

ModelEuresLocation = TypedDict('ModelEuresLocation', {
    'address_lines': NotRequired[list[str]],
    'building_address': NotRequired[ModelEuresBuildingAddress],
    'city_name': NotRequired[str],
    'country_code': NotRequired[str],
    'postal_code': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

ModelEuresBuildingAddress = TypedDict('ModelEuresBuildingAddress', {
    'building_number': NotRequired[str],
    'street_name': NotRequired[str],
    'unit': NotRequired[str],
}, total=False)

ModelEuresRemuneration = TypedDict('ModelEuresRemuneration', {
    'benefits_summaries': NotRequired[list[ModelEuresBenefitSummary]],
    'description': NotRequired[str],
    'remuneration_basis_code': NotRequired[str],
    'salaries': NotRequired[list[ModelEuresSalary]],
}, total=False)

ModelEuresSalary = TypedDict('ModelEuresSalary', {
    'currency_code': NotRequired[str],
    'maximum_salary': NotRequired[float],
    'minimum_salary': NotRequired[float],
    'paying_interval_code': NotRequired[str],
    'reference_salary': NotRequired[float],
    'remuneration_type_code': NotRequired[str],
}, total=False)

ModelEuresBenefitSummary = TypedDict('ModelEuresBenefitSummary', {
    'other_benefit': NotRequired[ModelEuresOtherBenefit],
}, total=False)

ModelEuresOtherBenefit = TypedDict('ModelEuresOtherBenefit', {
    'description': NotRequired[str],
    'other_benefit_type_codes': NotRequired[list[str]],
}, total=False)

ModelEuresEmploymentPeriod = TypedDict('ModelEuresEmploymentPeriod', {
    'end_date': NotRequired[str],
    'end_date_text': NotRequired[str],
    'period_description': NotRequired[str],
    'start_date': NotRequired[str],
    'start_date_text': NotRequired[str],
}, total=False)

ModelEuresFiltersResponseDoc = TypedDict('ModelEuresFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEuresFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEuresFiltersResponse = TypedDict('ModelEuresFiltersResponse', {
    'benefit_codes': NotRequired[list[ModelEuresFilterValue]],
    'connection_points': NotRequired[list[ModelEuresFilterValue]],
    'education_codes': NotRequired[list[ModelEuresFilterValue]],
    'eures_flag': NotRequired[list[ModelEuresFilterValue]],
    'experience_codes': NotRequired[list[ModelEuresFilterValue]],
    'keyword_scopes': NotRequired[list[ModelEuresFilterValue]],
    'language': NotRequired[str],
    'language_levels': NotRequired[list[ModelEuresFilterValue]],
    'languages': NotRequired[list[ModelEuresFilterValue]],
    'offering_codes': NotRequired[list[ModelEuresFilterValue]],
    'published_within': NotRequired[list[ModelEuresFilterValue]],
    'schedule_codes': NotRequired[list[ModelEuresFilterValue]],
    'sector_codes': NotRequired[list[ModelEuresFilterValue]],
    'sorts': NotRequired[list[ModelEuresFilterValue]],
    'total': NotRequired[int],
}, total=False)

ModelEuresFilterValue = TypedDict('ModelEuresFilterValue', {
    'children': NotRequired[list[ModelEuresFilterValue]],
    'code': NotRequired[str],
    'count': NotRequired[int],
    'label': NotRequired[str],
    'param': NotRequired[str],
}, total=False)

ModelDpsaPostsResponseDoc = TypedDict('ModelDpsaPostsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDpsaPostsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDpsaPostsResponse = TypedDict('ModelDpsaPostsResponse', {
    'circular': NotRequired[ModelDpsaCircularRef],
    'department_count': NotRequired[int],
    'departments': NotRequired[list[ModelDpsaDepartment]],
    'page_count': NotRequired[int],
    'post_count': NotRequired[int],
    'posting_date': NotRequired[str],
    'posts': NotRequired[list[ModelDpsaPost]],
    'section': NotRequired[ModelDpsaSectionRef],
}, total=False)

ModelDpsaSectionRef = TypedDict('ModelDpsaSectionRef', {
    'code': NotRequired[str],
    'group': NotRequired[str],
    'name': NotRequired[str],
    'pdf_url': NotRequired[str],
}, total=False)

ModelDpsaPost = TypedDict('ModelDpsaPost', {
    'annexure': NotRequired[str],
    'applications': NotRequired[str],
    'centre': NotRequired[str],
    'closing_date': NotRequired[str],
    'department': NotRequired[str],
    'duties': NotRequired[str],
    'echelon': NotRequired[str],
    'enquiries': NotRequired[str],
    'for_attention': NotRequired[str],
    'header_note': NotRequired[str],
    'note': NotRequired[str],
    'number': NotRequired[str],
    'province': NotRequired[str],
    'ref_no': NotRequired[str],
    'requirements': NotRequired[str],
    'salary': NotRequired[str],
    'sequence': NotRequired[int],
    'stipend': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelDpsaDepartment = TypedDict('ModelDpsaDepartment', {
    'annexure': NotRequired[str],
    'applications': NotRequired[str],
    'closing_date': NotRequired[str],
    'for_attention': NotRequired[str],
    'heading': NotRequired[str],
    'introduction': NotRequired[str],
    'name': NotRequired[str],
    'note': NotRequired[str],
    'post_numbers': NotRequired[list[str]],
    'province': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelDpsaCircularRef = TypedDict('ModelDpsaCircularRef', {
    'id': NotRequired[str],
    'number': NotRequired[int],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelDpsaPostResponseDoc = TypedDict('ModelDpsaPostResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDpsaPostResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDpsaPostResponse = TypedDict('ModelDpsaPostResponse', {
    'circular': NotRequired[ModelDpsaCircularRef],
    'department': NotRequired[ModelDpsaDepartment],
    'post': NotRequired[ModelDpsaPost],
    'posting_date': NotRequired[str],
    'section': NotRequired[ModelDpsaSectionRef],
}, total=False)

ModelDpsaCircularsResponseDoc = TypedDict('ModelDpsaCircularsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDpsaCircularsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDpsaCircularsResponse = TypedDict('ModelDpsaCircularsResponse', {
    'circulars': NotRequired[list[ModelDpsaCircularSummary]],
    'count': NotRequired[int],
}, total=False)

ModelDpsaCircularSummary = TypedDict('ModelDpsaCircularSummary', {
    'id': NotRequired[str],
    'last_modified': NotRequired[str],
    'number': NotRequired[int],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelDpsaCircularResponseDoc = TypedDict('ModelDpsaCircularResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDpsaCircularResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDpsaCircularResponse = TypedDict('ModelDpsaCircularResponse', {
    'directions': NotRequired[str],
    'full_document_url': NotRequired[str],
    'id': NotRequired[str],
    'number': NotRequired[int],
    'posting_date': NotRequired[str],
    'sections': NotRequired[list[ModelDpsaSection]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'whatsapp_channel_url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelDpsaSection = TypedDict('ModelDpsaSection', {
    'code': NotRequired[str],
    'group': NotRequired[str],
    'name': NotRequired[str],
    'pdf_url': NotRequired[str],
}, total=False)

ModelBuscadordeempleoVacancyResponseDoc = TypedDict('ModelBuscadordeempleoVacancyResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBuscadordeempleoVacancyResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBuscadordeempleoVacancyResponse = TypedDict('ModelBuscadordeempleoVacancyResponse', {
    'detail': NotRequired[ModelBuscadordeempleoSpedetail],
    'detail_status': NotRequired[str],
    'vacancy': NotRequired[ModelBuscadordeempleoVacancy],
}, total=False)

ModelBuscadordeempleoVacancy = TypedDict('ModelBuscadordeempleoVacancy', {
    'code': NotRequired[str],
    'contract_type': NotRequired[str],
    'department': NotRequired[str],
    'description': NotRequired[str],
    'disability': NotRequired[bool],
    'economic_sector': NotRequired[str],
    'education_level': NotRequired[str],
    'experience_months': NotRequired[int],
    'expires_at': NotRequired[str],
    'hydrocarbons': NotRequired[bool],
    'internship': NotRequired[bool],
    'municipality': NotRequired[str],
    'openings': NotRequired[int],
    'position': NotRequired[str],
    'providers': NotRequired[list[ModelBuscadordeempleoProvider]],
    'published_at': NotRequired[str],
    'rn': NotRequired[str],
    'row_number': NotRequired[str],
    'salary_range': NotRequired[str],
    'search_text': NotRequired[str],
    'telework': NotRequired[bool],
    'title': NotRequired[str],
}, total=False)

ModelBuscadordeempleoProvider = TypedDict('ModelBuscadordeempleoProvider', {
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBuscadordeempleoSpedetail = TypedDict('ModelBuscadordeempleoSpedetail', {
    'application_deadline': NotRequired[str],
    'associated_providers': NotRequired[str],
    'code': NotRequired[str],
    'company': NotRequired[str],
    'company_city': NotRequired[str],
    'contract_type': NotRequired[str],
    'description': NotRequired[str],
    'distribution': NotRequired[list[ModelBuscadordeempleoDistributionRow]],
    'education_level': NotRequired[str],
    'experience_months': NotRequired[str],
    'fields': NotRequired[list[ModelBuscadordeempleoDetailField]],
    'notice': NotRequired[str],
    'position': NotRequired[str],
    'salary': NotRequired[str],
    'telework': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBuscadordeempleoDetailField = TypedDict('ModelBuscadordeempleoDetailField', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelBuscadordeempleoDistributionRow = TypedDict('ModelBuscadordeempleoDistributionRow', {
    'department': NotRequired[str],
    'municipalities': NotRequired[list[str]],
}, total=False)

ModelBuscadordeempleoSearchResponseDoc = TypedDict('ModelBuscadordeempleoSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBuscadordeempleoSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBuscadordeempleoSearchResponse = TypedDict('ModelBuscadordeempleoSearchResponse', {
    'count': NotRequired[int],
    'departments': NotRequired[list[ModelBuscadordeempleoNameTotal]],
    'municipalities': NotRequired[list[ModelBuscadordeempleoNameTotal]],
    'page': NotRequired[int],
    'total_pages': NotRequired[int],
    'total_published': NotRequired[int],
    'total_results': NotRequired[int],
    'vacancies': NotRequired[list[ModelBuscadordeempleoVacancy]],
}, total=False)

ModelBuscadordeempleoNameTotal = TypedDict('ModelBuscadordeempleoNameTotal', {
    'name': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelBuscadordeempleoFiltersResponseDoc = TypedDict('ModelBuscadordeempleoFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBuscadordeempleoFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBuscadordeempleoFiltersResponse = TypedDict('ModelBuscadordeempleoFiltersResponse', {
    'contract_types': NotRequired[list[str]],
    'departments': NotRequired[list[ModelBuscadordeempleoNameTotal]],
    'education_levels': NotRequired[list[str]],
    'experience': NotRequired[list[ModelBuscadordeempleoExperienceOption]],
    'latest_publication_date': NotRequired[str],
    'municipalities': NotRequired[list[ModelBuscadordeempleoNameTotal]],
    'providers': NotRequired[list[str]],
    'salary_ranges': NotRequired[list[str]],
    'total_published': NotRequired[int],
    'total_results': NotRequired[int],
}, total=False)

ModelBuscadordeempleoExperienceOption = TypedDict('ModelBuscadordeempleoExperienceOption', {
    'label': NotRequired[str],
    'upstream': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelArbeitsagenturListResponseDoc = TypedDict('ModelArbeitsagenturListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelArbeitsagenturListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelArbeitsagenturListResponse = TypedDict('ModelArbeitsagenturListResponse', {
    'count': NotRequired[int],
    'items': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelArbeitsagenturSearchResponseDoc = TypedDict('ModelArbeitsagenturSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelArbeitsagenturSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelArbeitsagenturSearchResponse = TypedDict('ModelArbeitsagenturSearchResponse', {
    'facets': NotRequired[dict[str, Any]],
    'items': NotRequired[list[dict[str, Any]]],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'total': NotRequired[int],
    'wo_output': NotRequired[dict[str, Any]],
}, total=False)

ModelArbeitsagenturObjectResponseDoc = TypedDict('ModelArbeitsagenturObjectResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelArbeitsagenturFiltersResponseDoc = TypedDict('ModelArbeitsagenturFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelArbeitsagenturFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelArbeitsagenturFiltersResponse = TypedDict('ModelArbeitsagenturFiltersResponse', {
    'facets': NotRequired[dict[str, Any]],
    'labels': NotRequired[dict[str, dict[str, str]]],
    'suchbereich': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelArbeidsplassenSearchResponseDoc = TypedDict('ModelArbeidsplassenSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelArbeidsplassenSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelArbeidsplassenSearchResponse = TypedDict('ModelArbeidsplassenSearchResponse', {
    'ads': NotRequired[list[dict[str, Any]]],
    'facets': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'size': NotRequired[int],
    'total': NotRequired[int],
    'total_relation': NotRequired[str],
}, total=False)

ModelArbeidsplassenLocationsResponseDoc = TypedDict('ModelArbeidsplassenLocationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelArbeidsplassenLocationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelArbeidsplassenLocationsResponse = TypedDict('ModelArbeidsplassenLocationsResponse', {
    'counties': NotRequired[list[ModelArbeidsplassenCounty]],
    'county_count': NotRequired[int],
    'municipality_count': NotRequired[int],
    'postcode_count': NotRequired[int],
    'postcodes': NotRequired[list[ModelArbeidsplassenPostcode]],
}, total=False)

ModelArbeidsplassenPostcode = TypedDict('ModelArbeidsplassenPostcode', {
    'city': NotRequired[str],
    'postcode': NotRequired[str],
}, total=False)

ModelArbeidsplassenCounty = TypedDict('ModelArbeidsplassenCounty', {
    'abroad': NotRequired[bool],
    'code': NotRequired[str],
    'key': NotRequired[str],
    'label': NotRequired[str],
    'municipals': NotRequired[list[ModelArbeidsplassenMunicipality]],
}, total=False)

ModelArbeidsplassenMunicipality = TypedDict('ModelArbeidsplassenMunicipality', {
    'code': NotRequired[str],
    'key': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelArbeidsplassenFiltersResponseDoc = TypedDict('ModelArbeidsplassenFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelArbeidsplassenFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelArbeidsplassenFiltersResponse = TypedDict('ModelArbeidsplassenFiltersResponse', {
    'counties': NotRequired[list[ModelArbeidsplassenFacetGroup]],
    'countries': NotRequired[list[ModelArbeidsplassenFacet]],
    'distances_km': NotRequired[list[int]],
    'education': NotRequired[list[ModelArbeidsplassenFacet]],
    'engagement_type': NotRequired[list[ModelArbeidsplassenFacet]],
    'experience': NotRequired[list[ModelArbeidsplassenFacet]],
    'extent': NotRequired[list[ModelArbeidsplassenFacet]],
    'has_superrask_soknad': NotRequired[list[ModelArbeidsplassenFacet]],
    'need_drivers_license': NotRequired[list[ModelArbeidsplassenFacet]],
    'occupations': NotRequired[list[ModelArbeidsplassenFacetGroup]],
    'page_sizes': NotRequired[list[int]],
    'published': NotRequired[list[ModelArbeidsplassenFacet]],
    'remote': NotRequired[list[ModelArbeidsplassenFacet]],
    'sector': NotRequired[list[ModelArbeidsplassenFacet]],
    'sorts': NotRequired[list[str]],
    'summer_job': NotRequired[list[ModelArbeidsplassenFacet]],
    'total_ads': NotRequired[int],
    'total_positions': NotRequired[int],
    'under18': NotRequired[list[ModelArbeidsplassenFacet]],
    'work_language': NotRequired[list[ModelArbeidsplassenFacet]],
    'xmas_job': NotRequired[list[ModelArbeidsplassenFacet]],
}, total=False)

ModelArbeidsplassenFacet = TypedDict('ModelArbeidsplassenFacet', {
    'count': NotRequired[int],
    'key': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelArbeidsplassenFacetGroup = TypedDict('ModelArbeidsplassenFacetGroup', {
    'children': NotRequired[list[ModelArbeidsplassenFacet]],
    'count': NotRequired[int],
    'key': NotRequired[str],
}, total=False)

ModelArbeidsplassenAdResponseDoc = TypedDict('ModelArbeidsplassenAdResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelApplejobsSearchResponseDoc = TypedDict('ModelApplejobsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplejobsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelApplejobsSearchResponse = TypedDict('ModelApplejobsSearchResponse', {
    'jobs': NotRequired[list[ModelApplejobsAppleJob]],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelApplejobsAppleJob = TypedDict('ModelApplejobsAppleJob', {
    'country': NotRequired[str],
    'description': NotRequired[str],
    'employment_type': NotRequired[str],
    'id': NotRequired[str],
    'location': NotRequired[str],
    'locations': NotRequired[list[str]],
    'minimum_qualifications': NotRequired[str],
    'position_id': NotRequired[str],
    'posted_at': NotRequired[str],
    'preferred_qualifications': NotRequired[str],
    'responsibilities': NotRequired[str],
    'team': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelApplejobsLocationsResponseDoc = TypedDict('ModelApplejobsLocationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplejobsLocationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelApplejobsLocationsResponse = TypedDict('ModelApplejobsLocationsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'locations': NotRequired[list[ModelApplejobsLocationRef]],
    'query': NotRequired[str],
    'scope': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelApplejobsLocationRef = TypedDict('ModelApplejobsLocationRef', {
    'code': NotRequired[str],
    'level': NotRequired[str],
    'location': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelApplejobsJobResponseDoc = TypedDict('ModelApplejobsJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplejobsAppleJob],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonjobsSearchResponseDoc = TypedDict('ModelAmazonjobsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAmazonjobsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonjobsSearchResponse = TypedDict('ModelAmazonjobsSearchResponse', {
    'category': NotRequired[str],
    'country': NotRequired[str],
    'jobs': NotRequired[list[ModelAmazonjobsAmazonJob]],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelAmazonjobsAmazonJob = TypedDict('ModelAmazonjobsAmazonJob', {
    'apply_url': NotRequired[str],
    'basic_qualifications': NotRequired[str],
    'category': NotRequired[str],
    'city': NotRequired[str],
    'company': NotRequired[str],
    'country': NotRequired[str],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'location': NotRequired[str],
    'posted_at': NotRequired[str],
    'preferred_qualifications': NotRequired[str],
    'schedule_type': NotRequired[str],
    'state': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelAmazonjobsJobResponseDoc = TypedDict('ModelAmazonjobsJobResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAmazonjobsAmazonJob],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonjobsCategoriesResponseDoc = TypedDict('ModelAmazonjobsCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelAmazonjobsCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelAmazonjobsCategoriesResponse = TypedDict('ModelAmazonjobsCategoriesResponse', {
    'categories': NotRequired[list[ModelAmazonjobsCategoryRef]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelAmazonjobsCategoryRef = TypedDict('ModelAmazonjobsCategoryRef', {
    'category': NotRequired[str],
    'count': NotRequired[int],
}, total=False)

JobsAmazonJobsCategoriesResponse = ModelAmazonjobsCategoriesResponseDoc
JobsAmazonJobsCategoriesParams = TypedDict('JobsAmazonJobsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsAmazonJobsJobResponse = ModelAmazonjobsJobResponseDoc
JobsAmazonJobsJobParams = TypedDict('JobsAmazonJobsJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsAmazonJobsSearchResponse = ModelAmazonjobsSearchResponseDoc
JobsAmazonJobsSearchParams = TypedDict('JobsAmazonJobsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['administrative-support', 'applied-science', 'audio-video-photography-production', 'business-intelligence', 'business-merchant-development', 'buying-planning-instock-management', 'corporate-operations', 'customer-service', 'data-science', 'database-administration', 'design', 'economics', 'editorial-writing-content-management', 'facilities-maintenance-real-estate', 'finance-accounting', 'fulfillment-associate', 'fulfillment-operations-management', 'fulfillment-warehouse-associate', 'hardware-development', 'human-resources', 'investigation-loss-prevention', 'leadership-development-training', 'legal', 'machine-learning-science', 'marketing-pr', 'medical-health-safety', 'operations-it-support-engineering', 'procurement', 'project-program-product-management-non-tech', 'project-program-product-management-technical', 'public-policy', 'public-relations', 'research-science', 'sales-advertising-account-management', 'software-development', 'solutions-architect', 'supply-chain-transportation-management', 'systems-quality-security-engineering']],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['relevant', 'recent']],
}, total=False)

JobsAppleJobsJobResponse = ModelApplejobsJobResponseDoc
JobsAppleJobsJobParams = TypedDict('JobsAppleJobsJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsAppleJobsLocationsResponse = ModelApplejobsLocationsResponseDoc
JobsAppleJobsLocationsParams = TypedDict('JobsAppleJobsLocationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
}, total=False)

JobsAppleJobsSearchResponse = ModelApplejobsSearchResponseDoc
JobsAppleJobsSearchParams = TypedDict('JobsAppleJobsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

JobsArbeidsplassenAdResponse = ModelArbeidsplassenAdResponseDoc
JobsArbeidsplassenAdParams = TypedDict('JobsArbeidsplassenAdParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsArbeidsplassenFiltersResponse = ModelArbeidsplassenFiltersResponseDoc
JobsArbeidsplassenFiltersParams = TypedDict('JobsArbeidsplassenFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsArbeidsplassenLocationsResponse = ModelArbeidsplassenLocationsResponseDoc
JobsArbeidsplassenLocationsParams = TypedDict('JobsArbeidsplassenLocationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsArbeidsplassenSearchResponse = ModelArbeidsplassenSearchResponseDoc
JobsArbeidsplassenSearchParams = TypedDict('JobsArbeidsplassenSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[list[str]],
    'county': NotRequired[list[str]],
    'municipal': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'international': NotRequired[bool],
    'occupation_level1': NotRequired[list[str]],
    'occupation_level2': NotRequired[list[str]],
    'published': NotRequired[str],
    'sector': NotRequired[list[Literal['Offentlig', 'Privat', 'Ikke oppgitt']]],
    'extent': NotRequired[list[Literal['Heltid', 'Deltid', 'Ikke oppgitt']]],
    'engagement_type': NotRequired[list[Literal['Fast', 'Vikariat', 'Engasjement', 'Prosjekt', 'Åremål', 'Sesong', 'Feriejobb', 'Lærling', 'Trainee', 'Selvstendig næringsdrivende', 'Frilanser', 'Annet']]],
    'education': NotRequired[list[Literal['Ingen krav', 'Videregående', 'Fagbrev', 'Fagskole', 'Bachelor', 'Master', 'Forskningsgrad', 'Ikke oppgitt']]],
    'experience': NotRequired[list[Literal['ingen krav til arbeidserfaring', 'noe arbeidserfaring', 'mye arbeidserfaring', 'Ikke oppgitt']]],
    'remote': NotRequired[list[Literal['Kun hjemmekontor', 'Delvis hjemmekontor', 'Ingen mulighet for hjemmekontor', 'Ikke oppgitt']]],
    'work_language': NotRequired[list[Literal['Norsk', 'Engelsk', 'Skandinavisk', 'Samisk', 'Ikke oppgitt']]],
    'under18': NotRequired[list[Literal['true', 'false', 'Ikke oppgitt']]],
    'need_drivers_license': NotRequired[list[Literal['true', 'false', 'Ikke oppgitt']]],
    'summer_job': NotRequired[bool],
    'xmas_job': NotRequired[bool],
    'has_superrask_soknad': NotRequired[bool],
    'postcode': NotRequired[str],
    'distance': NotRequired[Literal[1, 3, 5, 7, 10, 20, 30, 50, 75, 100, 150]],
    'sort': NotRequired[Literal['relevant', 'published', 'expires']],
    'page': NotRequired[int],
    'size': NotRequired[Literal[25, 100]],
}, total=False)

JobsArbeitsagenturEmployerResponse = ModelArbeitsagenturObjectResponseDoc
JobsArbeitsagenturEmployerParams = TypedDict('JobsArbeitsagenturEmployerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'employer_hash': Required[str],
    'mit_praktikum': NotRequired[bool],
}, total=False)

JobsArbeitsagenturFiltersResponse = ModelArbeitsagenturFiltersResponseDoc
JobsArbeitsagenturFiltersParams = TypedDict('JobsArbeitsagenturFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'suchbereich': NotRequired[Literal['jobs', 'ausbildung', 'praktika']],
}, total=False)

JobsArbeitsagenturInternshipsResponse = ModelArbeitsagenturSearchResponseDoc
JobsArbeitsagenturInternshipsParams = TypedDict('JobsArbeitsagenturInternshipsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'was': NotRequired[str],
    'wo': NotRequired[str],
    'umkreis': NotRequired[int],
    'berufsfeld': NotRequired[list[str]],
    'beruf': NotRequired[list[str]],
    'branche': NotRequired[list[str]],
    'schlagworte': NotRequired[list[str]],
    'arbeitgeber': NotRequired[list[str]],
    'praktikumsart': NotRequired[list[Literal['Schülerpraktika', 'Freiwillige Praktika', 'Pflichtpraktika', 'Sonstige Praktika']]],
    'praktikumsort': NotRequired[list[str]],
    'sort': NotRequired[Literal['relevanz', 'entfernung']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsArbeitsagenturJobResponse = ModelArbeitsagenturObjectResponseDoc
JobsArbeitsagenturJobParams = TypedDict('JobsArbeitsagenturJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'refnr': Required[str],
}, total=False)

JobsArbeitsagenturJobsResponse = ModelArbeitsagenturSearchResponseDoc
JobsArbeitsagenturJobsParams = TypedDict('JobsArbeitsagenturJobsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'was': NotRequired[str],
    'wo': NotRequired[str],
    'umkreis': NotRequired[int],
    'koordinaten': NotRequired[str],
    'suchbereich': NotRequired[Literal['jobs', 'ausbildung']],
    'angebotsart': NotRequired[list[Literal['1', '2', '4', '34']]],
    'befristung': NotRequired[list[Literal['1', '2', '3']]],
    'arbeitszeit': NotRequired[list[Literal['vz', 'tz', 'snw', 'mj']]],
    'veroeffentlichtseit': NotRequired[Literal['0', '1', '7', '14', '28']],
    'branche': NotRequired[list[Literal['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29']]],
    'berufsfeld': NotRequired[list[str]],
    'beruf': NotRequired[list[str]],
    'weitereberufe': NotRequired[list[str]],
    'arbeitgeber': NotRequired[list[str]],
    'kundennummer': NotRequired[str],
    'arbeitsort': NotRequired[list[str]],
    'eintrittsdatum': NotRequired[str],
    'zeitarbeit': NotRequired[bool],
    'pav': NotRequired[bool],
    'externestellenboersen': NotRequired[bool],
    'behinderung': NotRequired[bool],
    'quereinstieg': NotRequired[bool],
    'homeoffice': NotRequired[str],
    'verguetung': NotRequired[str],
    'ausbildungsverguetung': NotRequired[str],
    'schulbildung': NotRequired[Literal['0', '1', '11', '2', '12', '3', '4', '5', '6']],
    'ausbildungsart': NotRequired[list[Literal['0', '1', '2']]],
    'aktualisiert_vor': NotRequired[str],
    'sort': NotRequired[Literal['relevanz', 'veroeffdatum', 'moddatum', 'eintrittsdatum', 'entfernung']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsArbeitsagenturOccupationsResponse = ModelArbeitsagenturListResponseDoc
JobsArbeitsagenturOccupationsParams = TypedDict('JobsArbeitsagenturOccupationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'suchbegriff': Required[str],
    'kind': NotRequired[Literal['arbeit', 'ausbildung']],
}, total=False)

JobsArbeitsagenturPlacesResponse = ModelArbeitsagenturListResponseDoc
JobsArbeitsagenturPlacesParams = TypedDict('JobsArbeitsagenturPlacesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'suchwort': NotRequired[str],
    'plz': NotRequired[str],
    'postfach': NotRequired[bool],
}, total=False)

JobsArbeitsagenturSuggestResponse = ModelArbeitsagenturListResponseDoc
JobsArbeitsagenturSuggestParams = TypedDict('JobsArbeitsagenturSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'suchbegriff': Required[str],
    'angebotsart': NotRequired[Literal['1', '2', '4', '34']],
    'typeahead': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

JobsBuscadordeempleoFiltersResponse = ModelBuscadordeempleoFiltersResponseDoc
JobsBuscadordeempleoFiltersParams = TypedDict('JobsBuscadordeempleoFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'department': NotRequired[str],
}, total=False)

JobsBuscadordeempleoSearchResponse = ModelBuscadordeempleoSearchResponseDoc
JobsBuscadordeempleoSearchParams = TypedDict('JobsBuscadordeempleoSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'department': NotRequired[str],
    'municipality': NotRequired[str],
    'education_level': NotRequired[str],
    'salary_range': NotRequired[str],
    'provider': NotRequired[str],
    'contract_type': NotRequired[str],
    'telework': NotRequired[Literal['true', 'false']],
    'published_since': NotRequired[str],
    'experience': NotRequired[Literal['up_to_6', 'over_6', 'up_to_24']],
    'internship': NotRequired[Literal['true', 'false']],
    'hydrocarbons': NotRequired[Literal['true', 'false']],
    'page': NotRequired[int],
}, total=False)

JobsBuscadordeempleoVacancyResponse = ModelBuscadordeempleoVacancyResponseDoc
JobsBuscadordeempleoVacancyParams = TypedDict('JobsBuscadordeempleoVacancyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
}, total=False)

JobsDpsaCircularResponse = ModelDpsaCircularResponseDoc
JobsDpsaCircularParams = TypedDict('JobsDpsaCircularParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'circular': Required[str],
}, total=False)

JobsDpsaCircularsResponse = ModelDpsaCircularsResponseDoc
JobsDpsaCircularsParams = TypedDict('JobsDpsaCircularsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsDpsaPostResponse = ModelDpsaPostResponseDoc
JobsDpsaPostParams = TypedDict('JobsDpsaPostParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'circular': Required[str],
    'section': Required[str],
    'post': Required[str],
}, total=False)

JobsDpsaPostsResponse = ModelDpsaPostsResponseDoc
JobsDpsaPostsParams = TypedDict('JobsDpsaPostsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'circular': Required[str],
    'section': Required[str],
}, total=False)

JobsEuresFiltersResponse = ModelEuresFiltersResponseDoc
JobsEuresFiltersParams = TypedDict('JobsEuresFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresJobResponse = ModelEuresJobResponseDoc
JobsEuresJobParams = TypedDict('JobsEuresJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresLocationsResponse = ModelEuresLocationsResponseDoc
JobsEuresLocationsParams = TypedDict('JobsEuresLocationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[str],
}, total=False)

JobsEuresOccupationsResponse = ModelEuresEscoResponseDoc
JobsEuresOccupationsParams = TypedDict('JobsEuresOccupationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresSearchResponse = ModelEuresSearchResponseDoc
JobsEuresSearchParams = TypedDict('JobsEuresSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'title': NotRequired[str],
    'description': NotRequired[str],
    'employer': NotRequired[str],
    'legal_id': NotRequired[str],
    'vacancy_id': NotRequired[str],
    'location_codes': NotRequired[str],
    'occupation_uris': NotRequired[str],
    'skill_uris': NotRequired[str],
    'experience_codes': NotRequired[str],
    'schedule_codes': NotRequired[str],
    'sector_codes': NotRequired[str],
    'education_codes': NotRequired[str],
    'offering_codes': NotRequired[str],
    'eures_flag': NotRequired[str],
    'benefit_codes': NotRequired[str],
    'languages': NotRequired[str],
    'min_posts': NotRequired[int],
    'published_within': NotRequired[Literal['LAST_DAY', 'LAST_THREE_DAYS', 'LAST_WEEK', 'LAST_MONTH']],
    'sort': NotRequired[Literal['BEST_MATCH', 'MOST_RECENT']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsEuresSkillsResponse = ModelEuresEscoResponseDoc
JobsEuresSkillsParams = TypedDict('JobsEuresSkillsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresStatsResponse = ModelEuresStatsResponseDoc
JobsEuresStatsParams = TypedDict('JobsEuresStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['country', 'occupation', 'sector', 'skill']],
}, total=False)

JobsFindajobFiltersResponse = ModelFindajobFiltersResponseDoc
JobsFindajobFiltersParams = TypedDict('JobsFindajobFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsFindajobJobResponse = ModelFindajobJobResponseDoc
JobsFindajobJobParams = TypedDict('JobsFindajobJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsFindajobLocationsResponse = ModelFindajobLocationsResponseDoc
JobsFindajobLocationsParams = TypedDict('JobsFindajobLocationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

JobsFindajobSearchResponse = ModelFindajobSearchResponseDoc
JobsFindajobSearchParams = TypedDict('JobsFindajobSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'include_all_keywords': NotRequired[str],
    'exclude_keywords': NotRequired[str],
    'location': NotRequired[str],
    'location_id': NotRequired[str],
    'distance_miles': NotRequired[Literal[1, 3, 5, 10, 20, 40, 1000]],
    'posted_within_days': NotRequired[int],
    'job_types': NotRequired[str],
    'job_patterns': NotRequired[str],
    'job_bases': NotRequired[str],
    'categories': NotRequired[str],
    'salary_bands': NotRequired[str],
    'disability_confident': NotRequired[bool],
    'sort': NotRequired[Literal['RELEVANCE', 'DATE', 'SALARY_DESC', 'SALARY_ASC']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsGoogleJobsJobResponse = ModelGooglejobsJobResponseDoc
JobsGoogleJobsJobParams = TypedDict('JobsGoogleJobsJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsGoogleJobsSearchResponse = ModelGooglejobsSearchResponseDoc
JobsGoogleJobsSearchParams = TypedDict('JobsGoogleJobsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

JobsHelloworkCodesResponse = ModelHelloworkCodesResponseDoc
JobsHelloworkCodesParams = TypedDict('JobsHelloworkCodesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['location', 'railway_line', 'labour_market', 'occupation', 'job_type', 'industry', 'licence']],
    'parent': NotRequired[str],
}, total=False)

JobsHelloworkFiltersResponse = ModelHelloworkFiltersResponseDoc
JobsHelloworkFiltersParams = TypedDict('JobsHelloworkFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsHelloworkJobResponse = ModelHelloworkJobResponseDoc
JobsHelloworkJobParams = TypedDict('JobsHelloworkJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'category_code': NotRequired[Literal['1', '2', '3', '4', '5']],
}, total=False)

JobsHelloworkSearchResponse = ModelHelloworkSearchResponseDoc
JobsHelloworkSearchParams = TypedDict('JobsHelloworkSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': NotRequired[Literal['1', '5', '2', '3', '4']],
    'work_style': NotRequired[str],
    'location_codes': NotRequired[str],
    'railway_line_codes': NotRequired[str],
    'labour_market_codes': NotRequired[str],
    'keyword': NotRequired[str],
    'keyword_mode': NotRequired[Literal['0', '1']],
    'exclude_keyword': NotRequired[str],
    'keyword_fields': NotRequired[str],
    'job_types': NotRequired[str],
    'occupation_codes': NotRequired[str],
    'employment_types': NotRequired[str],
    'posted_within': NotRequired[str],
    'age': NotRequired[int],
    'age_requirement': NotRequired[str],
    'contract_periods': NotRequired[str],
    'contract_renewal': NotRequired[str],
    'renewal_conditions': NotRequired[str],
    'monthly_wage_min': NotRequired[int],
    'wage_includes_allowances': NotRequired[bool],
    'hourly_wage_min': NotRequired[int],
    'graduates_accepted': NotRequired[bool],
    'education': NotRequired[Literal['1', '2', '3', '4', '5', '6']],
    'no_education_required': NotRequired[bool],
    'no_experience_required': NotRequired[bool],
    'no_licence_required': NotRequired[bool],
    'driving_licence': NotRequired[str],
    'licence_codes': NotRequired[str],
    'exclude_licence_codes': NotRequired[str],
    'bonus': NotRequired[bool],
    'work_start': NotRequired[str],
    'work_end': NotRequired[str],
    'exclude_hour_types': NotRequired[str],
    'overtime': NotRequired[Literal['1', '2']],
    'overtime_max_hours': NotRequired[int],
    'weekly_work_days': NotRequired[int],
    'weekly_work_days_mode': NotRequired[Literal['1', '2', '3']],
    'holidays': NotRequired[str],
    'two_day_weekend': NotRequired[Literal['1', '2']],
    'annual_holidays_min': NotRequired[int],
    'dispatch': NotRequired[str],
    'insurance': NotRequired[str],
    'retirement_age': NotRequired[Literal['1', '2']],
    'retirement_age_min': NotRequired[int],
    'housing': NotRequired[str],
    'childcare': NotRequired[bool],
    'employees': NotRequired[Literal['1', '2', '3', '4']],
    'industry_codes': NotRequired[str],
    'other_conditions': NotRequired[str],
    'feature_group_code': NotRequired[str],
    'feature_codes': NotRequired[str],
    'pr_logos': NotRequired[str],
    'job_numbers': NotRequired[str],
    'office_number': NotRequired[str],
    'sort': NotRequired[Literal['1', '2', '3', '4', '5', '6']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[10, 30, 50]],
}, total=False)

JobsHkiesFiltersResponse = ModelHkiesFiltersResponseDoc
JobsHkiesFiltersParams = TypedDict('JobsHkiesFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesJobResponse = ModelHkiesJobResponseDoc
JobsHkiesJobParams = TypedDict('JobsHkiesJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesJobTitlesResponse = ModelHkiesJobTitlesResponseDoc
JobsHkiesJobTitlesParams = TypedDict('JobsHkiesJobTitlesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'job_type': Required[str],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesSearchResponse = ModelHkiesSearchResponseDoc
JobsHkiesSearchParams = TypedDict('JobsHkiesSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
    'keyword': NotRequired[str],
    'job_type': NotRequired[str],
    'job_titles': NotRequired[str],
    'industry': NotRequired[str],
    'districts': NotRequired[str],
    'include_anywhere': NotRequired[bool],
    'pay_term': NotRequired[Literal['M', 'W', 'D', 'H']],
    'salary_from': NotRequired[int],
    'salary_to': NotRequired[int],
    'abundant': NotRequired[bool],
    'work_hours_from': NotRequired[str],
    'work_hours_to': NotRequired[str],
    'work_days': NotRequired[Literal['0.5', '1', '2', '3', '4', '5', '5.5', '6']],
    'job_nature': NotRequired[str],
    'employment_term': NotRequired[str],
    'education_from': NotRequired[str],
    'education_to': NotRequired[str],
    'experience_from': NotRequired[str],
    'experience_to': NotRequired[str],
    'cantonese': NotRequired[Literal['8', '6', '4', '0']],
    'mandarin': NotRequired[Literal['8', '6', '4', '0']],
    'english': NotRequired[Literal['8', '6', '4', '0']],
    'chinese_read_write': NotRequired[Literal['8', '4', '3', '2', '1']],
    'english_read_write': NotRequired[Literal['8', '4', '3', '2', '1']],
    'other_language': NotRequired[str],
    'other_language_fluency': NotRequired[Literal['6', '8']],
    'special_programme': NotRequired[Literal['RTA', 'RTE']],
    'welcome_group': NotRequired[Literal['pref_elder', 'pref_em', 'pref_na', 'pref_rp']],
    'gba': NotRequired[Literal['Y', 'N']],
    'employment_agency': NotRequired[Literal['Y', 'N']],
    'online_application': NotRequired[bool],
    'posted_from': NotRequired[str],
    'posted_to': NotRequired[str],
    'sort': NotRequired[Literal['post_dt_desc', 'post_dt_asc', 'salary_desc', 'salary_asc', 'yr_exp_asc', 'yr_exp_desc', 'edu_lvl_asc', 'edu_lvl_desc']],
    'page': NotRequired[int],
}, total=False)

JobsIbmJobsFiltersResponse = ModelIbmjobsFiltersResponseDoc
JobsIbmJobsFiltersParams = TypedDict('JobsIbmJobsFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsIbmJobsJobResponse = ModelIbmjobsJobResponseDoc
JobsIbmJobsJobParams = TypedDict('JobsIbmJobsJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsIbmJobsSearchResponse = ModelIbmjobsSearchResponseDoc
JobsIbmJobsSearchParams = TypedDict('JobsIbmJobsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'team': NotRequired[list[Literal['Cloud', 'Consulting', 'Data & Analytics', 'Design & UX', 'Enterprise Operations', 'Infrastructure & Technology', 'Product Management', 'Project Management', 'Research', 'Sales', 'Security', 'Software Engineering']]],
    'experience_level': NotRequired[list[Literal['Entry Level', 'Internship', 'Professional']]],
    'work_arrangement': NotRequired[list[Literal['Hybrid', 'Remote']]],
    'country': NotRequired[list[str]],
    'sort': NotRequired[Literal['relevance', 'newest', 'oldest', 'title_asc', 'title_desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsIndeedCountriesResponse = ModelIndeedCountriesResponseDoc
JobsIndeedCountriesParams = TypedDict('JobsIndeedCountriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsIndeedJobResponse = ModelIndeedJobResponseDoc
JobsIndeedJobParams = TypedDict('JobsIndeedJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'jk': Required[str],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIndeedLocationsSuggestResponse = ModelIndeedLocationSuggestResponseDoc
JobsIndeedLocationsSuggestParams = TypedDict('JobsIndeedLocationsSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIndeedSearchResponse = ModelIndeedSearchResponseDoc
JobsIndeedSearchParams = TypedDict('JobsIndeedSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'l': NotRequired[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
    'radius': NotRequired[int],
    'fromage': NotRequired[int],
    'cursor': NotRequired[str],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIskurDistrictsResponse = ModelIskurDistrictsResponseDoc
JobsIskurDistrictsParams = TypedDict('JobsIskurDistrictsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'province': Required[Literal['1', '2', '3', '4', '68', '5', '6', '7', '75', '8', '9', '10', '74', '72', '69', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '81', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '76', '32', '34', '35', '46', '78', '70', '36', '37', '38', '71', '39', '40', '79', '41', '42', '43', '44', '45', '47', '33', '48', '49', '50', '51', '52', '80', '53', '54', '55', '56', '57', '58', '63', '73', '59', '60', '61', '62', '64', '65', '77', '66', '67']],
}, total=False)

JobsIskurFiltersResponse = ModelIskurFiltersResponseDoc
JobsIskurFiltersParams = TypedDict('JobsIskurFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsIskurJobResponse = ModelIskurJobResponseDoc
JobsIskurJobParams = TypedDict('JobsIskurJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsIskurOccupationsResponse = ModelIskurOccupationsResponseDoc
JobsIskurOccupationsParams = TypedDict('JobsIskurOccupationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

JobsIskurSearchResponse = ModelIskurSearchResponseDoc
JobsIskurSearchParams = TypedDict('JobsIskurSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'province': NotRequired[Literal['1', '2', '3', '4', '68', '5', '6', '7', '75', '8', '9', '10', '74', '72', '69', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '81', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '76', '32', '34', '35', '46', '78', '70', '36', '37', '38', '71', '39', '40', '79', '41', '42', '43', '44', '45', '47', '33', '48', '49', '50', '51', '52', '80', '53', '54', '55', '56', '57', '58', '63', '73', '59', '60', '61', '62', '64', '65', '77', '66', '67']],
    'district': NotRequired[str],
    'occupation': NotRequired[str],
    'occupation_specialty': NotRequired[str],
    'employer_type': NotRequired[Literal['private', 'public']],
    'disability_only': NotRequired[bool],
    'shift_work': NotRequired[bool],
    'posting_no': NotRequired[str],
    'employer_name': NotRequired[str],
    'work_type': NotRequired[Literal['full_time', 'part_time']],
    'work_location': NotRequired[Literal['domestic', 'abroad']],
    'country': NotRequired[Literal['68', '2', '1', '693', '694', '695', '696', '3', '4', '5', '6', '697', '698', '233', '699', '132', '9', '700', '701', '0', '7', '702', '312', '703', '704', '705', '10', '706', '707', '708', '67', '113', '709', '710', '11', '12', '806', '999', '711', '712', '713', '714', '715', '716', '717', '212', '718', '719', '152', '70', '720', '721', '722', '723', '13', '14', '15', '724', '72', '292', '725', '726', '792', '793', '16', '794', '807', '795', '61', '796', '69', '172', '17', '797', '18', '19', '20', '21', '60', '22', '23', '24', '25', '26', '799', '800', '192', '801', '232', '28', '352', '29', '30', '802', '32', '803', '804', '805', '33', '332', '809', '34', '31', '808', '810', '811', '812', '813', '814', '35', '815', '816', '36', '37', '38', '817', '65', '818', '58', '39', '73', '40', '819', '820', '821', '66', '822', '59', '372', '823', '252', '824', '825', '826', '827', '56', '828', '41', '829', '42', '830', '43', '44', '831', '45', '832', '833', '834', '57', '835', '46', '836', '47', '840', '837', '839', '841', '842', '843', '844', '845', '846', '193', '847', '892', '848', '849', '594', '850', '64', '851', '92', '48', '852', '853', '71', '992', '63', '50', '51', '893', '854', '855', '112', '856', '8', '52', '593', '53', '54', '857', '55', '858', '859', '272', '861', '27', '62', '862', '49', '392', '863', '864']],
    'posted_within': NotRequired[Literal['all', '24h', '1w', '15d']],
    'education': NotRequired[Literal['5', '6', '8', '4', '3', '7', '1', '2', '10']],
    'sort': NotRequired[Literal['default', 'deadline_asc', 'deadline_desc']],
    'page': NotRequired[int],
}, total=False)

JobsJobbankJobResponse = ModelJobbankJobResponseDoc
JobsJobbankJobParams = TypedDict('JobsJobbankJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankJobTitlesSuggestResponse = ModelJobbankTitlesResponseDoc
JobsJobbankJobTitlesSuggestParams = TypedDict('JobsJobbankJobTitlesSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'size': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankJobHowToApplyResponse = ModelJobbankHowToApplyResponseDoc
JobsJobbankJobHowToApplyParams = TypedDict('JobsJobbankJobHowToApplyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankLocationsSuggestResponse = ModelJobbankLocationsResponseDoc
JobsJobbankLocationsSuggestParams = TypedDict('JobsJobbankLocationsSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'size': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankSearchResponse = ModelJobbankSearchResponseDoc
JobsJobbankSearchParams = TypedDict('JobsJobbankSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'province': NotRequired[list[Literal['AB', 'BC', 'MB', 'NB', 'NL', 'NT', 'NS', 'NU', 'ON', 'PE', 'QC', 'SK', 'YT']]],
    'city_id': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'distance': NotRequired[int],
    'date_posted': NotRequired[Literal['2', '30', '+30']],
    'job_source': NotRequired[list[Literal['16', '¬16']]],
    'employer_type': NotRequired[list[Literal['3', '4', '5', '¬1']]],
    'work_period': NotRequired[list[Literal['F', 'P', 'X']]],
    'work_term': NotRequired[list[Literal['P', 'T', 'S', 'C', 'X']]],
    'experience': NotRequired[list[Literal['0', '1', '2', '3']]],
    'work_language': NotRequired[list[Literal['E', 'F', 'B', 'X']]],
    'education': NotRequired[list[Literal['A', 'B', 'C', '1']]],
    'salary': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E', 'X']]],
    'hourly_wage': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E']]],
    'shift': NotRequired[list[Literal['D', 'M', 'W', 'E', 'O', 'S', 'N', 'C', 'T', 'F']]],
    'apply_method': NotRequired[list[Literal['resumesharing', 'email', 'mail', 'online', 'inperson', 'phone', 'fax']]],
    'job_group': NotRequired[list[Literal['student_jobs', 'exclude_student_jobs', 'apprentice_jobs', 'exclude_apprentice_jobs', 'ongoing_recruitment', 'canadians_and_authorized_workers', 'international_candidates', 'indigenous_people', 'persons_with_disabilities', 'newcomers', 'older_workers', 'veterans', 'youth', 'visible_minority']]],
    'noc': NotRequired[list[str]],
    'skill_category': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'sort': NotRequired[Literal['best_match', 'date']],
    'page': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankSearchFacetsResponse = ModelJobbankFacetsResponseDoc
JobsJobbankSearchFacetsParams = TypedDict('JobsJobbankSearchFacetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'province': NotRequired[list[Literal['AB', 'BC', 'MB', 'NB', 'NL', 'NT', 'NS', 'NU', 'ON', 'PE', 'QC', 'SK', 'YT']]],
    'city_id': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'distance': NotRequired[int],
    'date_posted': NotRequired[Literal['2', '30', '+30']],
    'job_source': NotRequired[list[Literal['16', '¬16']]],
    'employer_type': NotRequired[list[Literal['3', '4', '5', '¬1']]],
    'work_period': NotRequired[list[Literal['F', 'P', 'X']]],
    'work_term': NotRequired[list[Literal['P', 'T', 'S', 'C', 'X']]],
    'experience': NotRequired[list[Literal['0', '1', '2', '3']]],
    'work_language': NotRequired[list[Literal['E', 'F', 'B', 'X']]],
    'education': NotRequired[list[Literal['A', 'B', 'C', '1']]],
    'salary': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E', 'X']]],
    'hourly_wage': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E']]],
    'shift': NotRequired[list[Literal['D', 'M', 'W', 'E', 'O', 'S', 'N', 'C', 'T', 'F']]],
    'apply_method': NotRequired[list[Literal['resumesharing', 'email', 'mail', 'online', 'inperson', 'phone', 'fax']]],
    'job_group': NotRequired[list[Literal['student_jobs', 'exclude_student_jobs', 'apprentice_jobs', 'exclude_apprentice_jobs', 'ongoing_recruitment', 'canadians_and_authorized_workers', 'international_candidates', 'indigenous_people', 'persons_with_disabilities', 'newcomers', 'older_workers', 'veterans', 'youth', 'visible_minority']]],
    'noc': NotRequired[list[str]],
    'skill_category': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'sort': NotRequired[Literal['best_match', 'date']],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobroomJobResponse = ModelJobroomJobResponseDoc
JobsJobroomJobParams = TypedDict('JobsJobroomJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsJobroomLocalitiesSuggestResponse = ModelJobroomLocalitiesResponseDoc
JobsJobroomLocalitiesSuggestParams = TypedDict('JobsJobroomLocalitiesSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'size': NotRequired[int],
    'all_zip_codes': NotRequired[bool],
}, total=False)

JobsJobroomOccupationLabelsResponse = ModelJobroomOccupationLabelsResponseDoc
JobsJobroomOccupationLabelsParams = TypedDict('JobsJobroomOccupationLabelsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['AVAM', 'BFS', 'CHISCO3', 'CHISCO5', 'X28']],
    'code': Required[str],
    'lang': NotRequired[Literal['de', 'fr', 'it', 'en']],
}, total=False)

JobsJobroomOccupationsSuggestResponse = ModelJobroomOccupationsResponseDoc
JobsJobroomOccupationsSuggestParams = TypedDict('JobsJobroomOccupationsSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'types': NotRequired[list[Literal['AVAM', 'BFS', 'CHISCO3', 'CHISCO5', 'X28']]],
    'lang': NotRequired[Literal['de', 'fr', 'it', 'en']],
    'size': NotRequired[int],
}, total=False)

JobsJobroomSearchResponse = ModelJobroomSearchResponseDoc
JobsJobroomSearchParams = TypedDict('JobsJobroomSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[list[str]],
    'occupation': NotRequired[list[str]],
    'canton': NotRequired[list[Literal['AG', 'AI', 'AR', 'BE', 'BL', 'BS', 'FR', 'GE', 'GL', 'GR', 'JU', 'LU', 'NE', 'NW', 'OW', 'SG', 'SH', 'SO', 'SZ', 'TG', 'TI', 'UR', 'VD', 'VS', 'ZG', 'ZH', 'FL']]],
    'company': NotRequired[str],
    'contract_type': NotRequired[Literal['permanent', 'temporary']],
    'workload_min': NotRequired[int],
    'workload_max': NotRequired[int],
    'online_since': NotRequired[int],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'distance': NotRequired[int],
    'sort': NotRequired[Literal['date_desc', 'date_asc', 'score']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsJobroomSearchFiltersResponse = ModelJobroomFiltersResponseDoc
JobsJobroomSearchFiltersParams = TypedDict('JobsJobroomSearchFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsAshbyBoardResponse = ModelJobsBoardResponseDoc
JobsAshbyBoardParams = TypedDict('JobsAshbyBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'org': Required[str],
    'include_compensation': NotRequired[bool],
}, total=False)

JobsCompanySearchResponse = ModelJobsSearchResponseDoc
JobsCompanySearchParams = TypedDict('JobsCompanySearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

JobsEightfoldBoardResponse = ModelJobsBoardResponseDoc
JobsEightfoldBoardParams = TypedDict('JobsEightfoldBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tenant': Required[str],
    'domain': Required[str],
    'query': NotRequired[str],
    'location': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsEightfoldJobResponse = ModelJobsJobResponseDoc
JobsEightfoldJobParams = TypedDict('JobsEightfoldJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tenant': Required[str],
    'domain': Required[str],
    'id': Required[str],
}, total=False)

JobsGemBoardResponse = ModelJobsBoardResponseDoc
JobsGemBoardParams = TypedDict('JobsGemBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
}, total=False)

JobsGreenhouseBoardResponse = ModelJobsBoardResponseDoc
JobsGreenhouseBoardParams = TypedDict('JobsGreenhouseBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'token': Required[str],
    'content': NotRequired[bool],
}, total=False)

JobsGreenhouseJobResponse = ModelJobsJobResponseDoc
JobsGreenhouseJobParams = TypedDict('JobsGreenhouseJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'token': Required[str],
    'id': Required[str],
}, total=False)

JobsGupyBoardResponse = ModelJobsBoardResponseDoc
JobsGupyBoardParams = TypedDict('JobsGupyBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
}, total=False)

JobsGupyJobResponse = ModelJobsJobResponseDoc
JobsGupyJobParams = TypedDict('JobsGupyJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsHiringSignalsResponse = ModelJobsSignalsResponseDoc
JobsHiringSignalsParams = TypedDict('JobsHiringSignalsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'provider': Required[Literal['greenhouse', 'lever', 'ashby', 'workday', 'smartrecruiters', 'workable', 'recruitee', 'rippling', 'personio', 'teamtailor', 'oracle', 'ukg', 'icims', 'eightfold', 'gem', 'pinpoint']],
    'token': NotRequired[str],
    'company': NotRequired[str],
    'org': NotRequired[str],
    'tenant': NotRequired[str],
    'datacenter': NotRequired[str],
    'site': NotRequired[str],
    'host': NotRequired[str],
    'board': NotRequired[str],
    'domain': NotRequired[str],
}, total=False)

JobsIcimsBoardResponse = ModelJobsBoardResponseDoc
JobsIcimsBoardParams = TypedDict('JobsIcimsBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'domain': Required[str],
    'keywords': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsIcimsJobResponse = ModelJobsJobResponseDoc
JobsIcimsJobParams = TypedDict('JobsIcimsJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'domain': Required[str],
    'id': Required[str],
    'lang': NotRequired[str],
}, total=False)

JobsLeverPostingResponse = ModelJobsJobResponseDoc
JobsLeverPostingParams = TypedDict('JobsLeverPostingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsLeverPostingsResponse = ModelJobsBoardResponseDoc
JobsLeverPostingsParams = TypedDict('JobsLeverPostingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsOracleBoardResponse = ModelJobsBoardResponseDoc
JobsOracleBoardParams = TypedDict('JobsOracleBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'host': Required[str],
    'site': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsOracleJobResponse = ModelJobsJobResponseDoc
JobsOracleJobParams = TypedDict('JobsOracleJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'host': Required[str],
    'site': Required[str],
    'id': Required[str],
}, total=False)

JobsPersonioFeedResponse = ModelJobsBoardResponseDoc
JobsPersonioFeedParams = TypedDict('JobsPersonioFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsPhenomBoardResponse = ModelJobsBoardResponseDoc
JobsPhenomBoardParams = TypedDict('JobsPhenomBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'domain': Required[str],
    'keywords': NotRequired[str],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'sort': NotRequired[Literal['relevant', 'recent']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsPhenomJobResponse = ModelJobsJobResponseDoc
JobsPhenomJobParams = TypedDict('JobsPhenomJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'domain': Required[str],
    'id': Required[str],
}, total=False)

JobsPinpointBoardResponse = ModelJobsBoardResponseDoc
JobsPinpointBoardParams = TypedDict('JobsPinpointBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
}, total=False)

JobsRecruiteeOfferResponse = ModelJobsJobResponseDoc
JobsRecruiteeOfferParams = TypedDict('JobsRecruiteeOfferParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsRecruiteeOffersResponse = ModelJobsBoardResponseDoc
JobsRecruiteeOffersParams = TypedDict('JobsRecruiteeOffersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsRipplingBoardResponse = ModelJobsBoardResponseDoc
JobsRipplingBoardParams = TypedDict('JobsRipplingBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsRipplingJobResponse = ModelJobsJobResponseDoc
JobsRipplingJobParams = TypedDict('JobsRipplingJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsSmartrecruitersPostingResponse = ModelJobsJobResponseDoc
JobsSmartrecruitersPostingParams = TypedDict('JobsSmartrecruitersPostingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsSmartrecruitersPostingsResponse = ModelJobsBoardResponseDoc
JobsSmartrecruitersPostingsParams = TypedDict('JobsSmartrecruitersPostingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsTeamtailorJobsResponse = ModelJobsBoardResponseDoc
JobsTeamtailorJobsParams = TypedDict('JobsTeamtailorJobsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsUkgBoardResponse = ModelJobsBoardResponseDoc
JobsUkgBoardParams = TypedDict('JobsUkgBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tenant': Required[str],
    'board': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsWorkablePostingResponse = ModelJobsJobResponseDoc
JobsWorkablePostingParams = TypedDict('JobsWorkablePostingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsWorkablePostingsResponse = ModelJobsBoardResponseDoc
JobsWorkablePostingsParams = TypedDict('JobsWorkablePostingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'company': Required[str],
    'search': NotRequired[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsWorkdayBoardResponse = ModelJobsBoardResponseDoc
JobsWorkdayBoardParams = TypedDict('JobsWorkdayBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tenant': Required[str],
    'datacenter': Required[str],
    'site': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsWorkdayJobResponse = ModelJobsJobResponseDoc
JobsWorkdayJobParams = TypedDict('JobsWorkdayJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tenant': Required[str],
    'datacenter': Required[str],
    'site': Required[str],
    'path': Required[str],
}, total=False)

JobsJobtechAdResponse = ModelJobtechAdResponseDoc
JobsJobtechAdParams = TypedDict('JobsJobtechAdParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsJobtechCompleteResponse = ModelJobtechCompleteResponseDoc
JobsJobtechCompleteParams = TypedDict('JobsJobtechCompleteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'qfields': NotRequired[list[Literal['occupation', 'skill', 'location', 'employer']]],
    'published_before': NotRequired[str],
    'published_after': NotRequired[str],
    'occupation_name': NotRequired[list[str]],
    'occupation_group': NotRequired[list[str]],
    'occupation_field': NotRequired[list[str]],
    'occupation_collection': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'language': NotRequired[list[str]],
    'worktime_extent': NotRequired[list[str]],
    'parttime_min': NotRequired[float],
    'parttime_max': NotRequired[float],
    'driving_license_required': NotRequired[bool],
    'driving_license': NotRequired[list[str]],
    'employment_type': NotRequired[list[str]],
    'experience': NotRequired[bool],
    'municipality': NotRequired[list[str]],
    'region': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'workplace_model': NotRequired[list[str]],
    'unspecified_sweden_workplace': NotRequired[bool],
    'abroad': NotRequired[bool],
    'remote': NotRequired[bool],
    'open_for_all': NotRequired[bool],
    'trainee': NotRequired[bool],
    'larling': NotRequired[bool],
    'franchise': NotRequired[bool],
    'hire_work_place': NotRequired[bool],
    'position': NotRequired[list[str]],
    'position_radius': NotRequired[list[str]],
    'employer': NotRequired[list[str]],
    'duration': NotRequired[list[str]],
    'label': NotRequired[list[str]],
    'freetext_bool_method': NotRequired[Literal['and', 'or']],
    'disable_smart_freetext': NotRequired[bool],
    'enable_false_negative': NotRequired[bool],
    'limit': NotRequired[int],
    'contextual': NotRequired[bool],
}, total=False)

JobsJobtechSearchResponse = ModelJobtechSearchResponseDoc
JobsJobtechSearchParams = TypedDict('JobsJobtechSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'qfields': NotRequired[list[Literal['occupation', 'skill', 'location', 'employer']]],
    'published_before': NotRequired[str],
    'published_after': NotRequired[str],
    'occupation_name': NotRequired[list[str]],
    'occupation_group': NotRequired[list[str]],
    'occupation_field': NotRequired[list[str]],
    'occupation_collection': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'language': NotRequired[list[str]],
    'worktime_extent': NotRequired[list[str]],
    'parttime_min': NotRequired[float],
    'parttime_max': NotRequired[float],
    'driving_license_required': NotRequired[bool],
    'driving_license': NotRequired[list[str]],
    'employment_type': NotRequired[list[str]],
    'experience': NotRequired[bool],
    'municipality': NotRequired[list[str]],
    'region': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'workplace_model': NotRequired[list[str]],
    'unspecified_sweden_workplace': NotRequired[bool],
    'abroad': NotRequired[bool],
    'remote': NotRequired[bool],
    'open_for_all': NotRequired[bool],
    'trainee': NotRequired[bool],
    'larling': NotRequired[bool],
    'franchise': NotRequired[bool],
    'hire_work_place': NotRequired[bool],
    'position': NotRequired[list[str]],
    'position_radius': NotRequired[list[str]],
    'employer': NotRequired[list[str]],
    'duration': NotRequired[list[str]],
    'label': NotRequired[list[str]],
    'freetext_bool_method': NotRequired[Literal['and', 'or']],
    'disable_smart_freetext': NotRequired[bool],
    'enable_false_negative': NotRequired[bool],
    'relevance_threshold': NotRequired[float],
    'resdet': NotRequired[Literal['full', 'brief']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'pubdate-desc', 'pubdate-asc', 'applydate-desc', 'applydate-asc', 'updated', 'id']],
    'stats': NotRequired[list[Literal['occupation-name', 'occupation-group', 'occupation-field', 'country', 'municipality', 'region']]],
    'stats_limit': NotRequired[int],
}, total=False)

JobsJobtechTaxonomyAutocompleteResponse = ModelJobtechConceptsResponseDoc
JobsJobtechTaxonomyAutocompleteParams = TypedDict('JobsJobtechTaxonomyAutocompleteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'type': NotRequired[list[str]],
    'related_ids': NotRequired[list[str]],
    'relation': NotRequired[Literal['broad-match', 'broader', 'close-match', 'essential', 'essential-for', 'exact-match', 'narrow-match', 'narrower', 'optional', 'optional-for', 'possible-combination', 'related', 'substitutability', 'substitutability-from', 'substitutability-to', 'substituted-by', 'unlikely-combination']],
    'search_type': NotRequired[Literal['contains', 'starts-with']],
    'include_deprecated': NotRequired[bool],
    'version': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsJobtechTaxonomyConceptsResponse = ModelJobtechConceptsResponseDoc
JobsJobtechTaxonomyConceptsParams = TypedDict('JobsJobtechTaxonomyConceptsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[list[str]],
    'id': NotRequired[str],
    'preferred_label': NotRequired[str],
    'related_ids': NotRequired[list[str]],
    'relation': NotRequired[Literal['broad-match', 'broader', 'close-match', 'essential', 'essential-for', 'exact-match', 'narrow-match', 'narrower', 'optional', 'optional-for', 'possible-combination', 'related', 'substitutability', 'substitutability-from', 'substitutability-to', 'substituted-by', 'unlikely-combination']],
    'deprecated': NotRequired[bool],
    'include_deprecated': NotRequired[bool],
    'include_legacy_information': NotRequired[bool],
    'version': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsJobtechTaxonomyTypesResponse = ModelJobtechTypesResponseDoc
JobsJobtechTaxonomyTypesParams = TypedDict('JobsJobtechTaxonomyTypesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'version': NotRequired[str],
}, total=False)

JobsJobtechTaxonomyVersionsResponse = ModelJobtechVersionsResponseDoc
JobsJobtechTaxonomyVersionsParams = TypedDict('JobsJobtechTaxonomyVersionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsKarirhubCodesResponse = ModelKarirhubCodesResponseDoc
JobsKarirhubCodesParams = TypedDict('JobsKarirhubCodesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'list': Required[Literal['job_types', 'educations', 'job_functions', 'industries', 'provinces', 'cities', 'disabilities', 'platforms', 'physicals']],
    'keyword': NotRequired[str],
}, total=False)

JobsKarirhubSearchResponse = ModelKarirhubSearchResponseDoc
JobsKarirhubSearchParams = TypedDict('JobsKarirhubSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': NotRequired[str],
    'provinces': NotRequired[str],
    'cities': NotRequired[str],
    'job_types': NotRequired[str],
    'educations': NotRequired[str],
    'industries': NotRequired[str],
    'job_functions': NotRequired[str],
    'skills': NotRequired[str],
    'physicals': NotRequired[str],
    'disabilities': NotRequired[str],
    'platforms': NotRequired[str],
    'platform_type': NotRequired[Literal['internal', 'external']],
    'employers': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsKarirhubSkillsResponse = ModelKarirhubSkillsResponseDoc
JobsKarirhubSkillsParams = TypedDict('JobsKarirhubSkillsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsKarirhubVacancyResponse = ModelKarirhubVacancyResponseDoc
JobsKarirhubVacancyParams = TypedDict('JobsKarirhubVacancyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsMetaJobsJobResponse = ModelMetajobsJobResponseDoc
JobsMetaJobsJobParams = TypedDict('JobsMetaJobsJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsMetaJobsListResponse = ModelMetajobsListResponseDoc
JobsMetaJobsListParams = TypedDict('JobsMetaJobsListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsMetaJobsSearchResponse = ModelMetajobsSearchResponseDoc
JobsMetaJobsSearchParams = TypedDict('JobsMetaJobsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'teams': NotRequired[list[str]],
    'roles': NotRequired[list[str]],
    'offices': NotRequired[list[str]],
    'is_remote_only': NotRequired[bool],
    'sort_by_new': NotRequired[bool],
    'results_per_page': NotRequired[Literal['all', 'five', 'ten']],
}, total=False)

JobsMpsvCodelistsResponse = ModelMpsvCodelistResponseDoc
JobsMpsvCodelistsParams = TypedDict('JobsMpsvCodelistsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'name': NotRequired[Literal['DobaZavazku', 'Dovednost', 'Jazyk', 'OborCinnostiProVm', 'PracovnePravniVztah', 'ProfeseCzIsco', 'Smennost', 'StavVolnehoMista', 'TypMistaVykonuPrace', 'TypMzdy', 'TypStavebnihoObjektu', 'UrovenZnalostiJazyka', 'Uvazek', 'Vhodnost', 'VhodnostProTypZamestnance', 'VyhodyVolnehoMista', 'VzdelaniDetailniKategorie', 'VzdelaniKkov', 'VzdelaniRozsireneKategorie', 'ZverejnovatVpm']],
}, total=False)

JobsMpsvDistrictsResponse = ModelMpsvDistrictsResponseDoc
JobsMpsvDistrictsParams = TypedDict('JobsMpsvDistrictsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region_id': NotRequired[int],
}, total=False)

JobsMpsvJobResponse = ModelMpsvJobResponseDoc
JobsMpsvJobParams = TypedDict('JobsMpsvJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsMpsvMunicipalitiesResponse = ModelMpsvMunicipalitiesResponseDoc
JobsMpsvMunicipalitiesParams = TypedDict('JobsMpsvMunicipalitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'district_id': Required[int],
}, total=False)

JobsMpsvRegionsResponse = ModelMpsvRegionsResponseDoc
JobsMpsvRegionsParams = TypedDict('JobsMpsvRegionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsMpsvSearchResponse = ModelMpsvSearchResponseDoc
JobsMpsvSearchParams = TypedDict('JobsMpsvSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'profession': NotRequired[str],
    'employer': NotRequired[str],
    'ico': NotRequired[str],
    'reference_number': NotRequired[str],
    'region_id': NotRequired[int],
    'district_ids': NotRequired[str],
    'municipality_code': NotRequired[str],
    'include_unspecified_address': NotRequired[bool],
    'field_id': NotRequired[int],
    'cz_isco_ids': NotRequired[str],
    'language_id': NotRequired[int],
    'language_level_id': NotRequired[int],
    'education_ids': NotRequired[str],
    'min_wage': NotRequired[int],
    'wage_type_id': NotRequired[int],
    'employment_relation_ids': NotRequired[str],
    'shift_ids': NotRequired[str],
    'suitable_for_ids': NotRequired[str],
    'low_vision_suitability_ids': NotRequired[str],
    'blind_suitability_ids': NotRequired[str],
    'benefit_ids': NotRequired[str],
    'changed_within_days': NotRequired[int],
    'long_term_unfilled': NotRequired[bool],
    'non_eu_foreigners': NotRequired[bool],
    'employee_card': NotRequired[bool],
    'blue_card': NotRequired[bool],
    'asylum': NotRequired[bool],
    'qualified_employee': NotRequired[bool],
    'extraordinary_visa': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'profession', 'education']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsMycareersfutureCompaniesSearchResponse = ModelMycareersfutureCompaniesResponseDoc
JobsMycareersfutureCompaniesSearchParams = TypedDict('JobsMycareersfutureCompaniesSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureCompanyResponse = ModelMycareersfutureCompanyResponseDoc
JobsMycareersfutureCompanyParams = TypedDict('JobsMycareersfutureCompanyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'uen': Required[str],
}, total=False)

JobsMycareersfutureCompanyJobsResponse = ModelMycareersfutureCompanyJobsResponseDoc
JobsMycareersfutureCompanyJobsParams = TypedDict('JobsMycareersfutureCompanyJobsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'uen': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureJobResponse = ModelMycareersfutureJobResponseDoc
JobsMycareersfutureJobParams = TypedDict('JobsMycareersfutureJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'uuid': Required[str],
    'lang': NotRequired[Literal['zh-Hans', 'ms', 'ta']],
}, total=False)

JobsMycareersfutureJobTitlesSuggestResponse = ModelMycareersfutureTitlesResponseDoc
JobsMycareersfutureJobTitlesSuggestParams = TypedDict('JobsMycareersfutureJobTitlesSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

JobsMycareersfutureSearchResponse = ModelMycareersfutureSearchResponseDoc
JobsMycareersfutureSearchParams = TypedDict('JobsMycareersfutureSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'salary': NotRequired[int],
    'category': NotRequired[list[str]],
    'employment_type': NotRequired[list[Literal['Permanent', 'Full Time', 'Part Time', 'Contract', 'Flexi-work', 'Temporary', 'Freelance', 'Internship/Attachment']]],
    'position_level': NotRequired[list[Literal['Senior Management', 'Middle Management', 'Manager', 'Professional', 'Senior Executive', 'Executive', 'Junior Executive', 'Non-executive', 'Fresh/entry level']]],
    'district_id': NotRequired[list[str]],
    'scheme_id': NotRequired[list[Literal['1', '2', '3', '4', '5', '6', '7', '8']]],
    'flexible_work_arrangement': NotRequired[list[Literal['1', '2', '3', '4', '5', '6']]],
    'posting_company': NotRequired[list[Literal['direct', 'third_party']]],
    'responsive_employer': NotRequired[bool],
    'sort': NotRequired[Literal['relevancy', 'date', 'salary']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureSearchFiltersResponse = ModelMycareersfutureFiltersResponseDoc
JobsMycareersfutureSearchFiltersParams = TypedDict('JobsMycareersfutureSearchFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsMycareersfutureSkillsSuggestResponse = ModelMycareersfutureSkillsResponseDoc
JobsMycareersfutureSkillsSuggestParams = TypedDict('JobsMycareersfutureSkillsSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

JobsMymsdFiltersResponse = ModelMymsdFiltersResponseDoc
JobsMymsdFiltersParams = TypedDict('JobsMymsdFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsMymsdJobResponse = ModelMymsdJobResponseDoc
JobsMymsdJobParams = TypedDict('JobsMymsdJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsMymsdLocationsResponse = ModelMymsdLocationsResponseDoc
JobsMymsdLocationsParams = TypedDict('JobsMymsdLocationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'mode': NotRequired[Literal['startswith', 'contains']],
    'limit': NotRequired[int],
}, total=False)

JobsMymsdSearchResponse = ModelMymsdSearchResponseDoc
JobsMymsdSearchParams = TypedDict('JobsMymsdSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'occupation_groups': NotRequired[str],
    'regions': NotRequired[str],
    'districts': NotRequired[str],
}, total=False)

JobsNcsFiltersResponse = ModelNcsFiltersResponseDoc
JobsNcsFiltersParams = TypedDict('JobsNcsFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsNcsFunctionalAreasResponse = ModelNcsFunctionalAreasResponseDoc
JobsNcsFunctionalAreasParams = TypedDict('JobsNcsFunctionalAreasParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'area_id': NotRequired[int],
}, total=False)

JobsNcsInternationalResponse = ModelNcsSearchResponseDoc
JobsNcsInternationalParams = TypedDict('JobsNcsInternationalParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsNcsJobResponse = ModelNcsJobResponseDoc
JobsNcsJobParams = TypedDict('JobsNcsJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsNcsSearchResponse = ModelNcsSearchResponseDoc
JobsNcsSearchParams = TypedDict('JobsNcsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'states': NotRequired[list[str]],
    'cities': NotRequired[list[str]],
    'job_types': NotRequired[list[Literal['full_time', 'part_time', 'contract', 'internship', 'freelance']]],
    'functional_areas': NotRequired[list[str]],
    'functional_roles': NotRequired[list[str]],
    'skills': NotRequired[list[str]],
    'education': NotRequired[list[str]],
    'organizations': NotRequired[list[str]],
    'job_titles': NotRequired[list[str]],
    'categories': NotRequired[list[str]],
    'gender': NotRequired[Literal['male', 'female', 'any', 'transgender']],
    'min_experience': NotRequired[int],
    'max_experience': NotRequired[int],
    'min_salary': NotRequired[int],
    'max_salary': NotRequired[int],
    'posted_within_days': NotRequired[int],
    'government_only': NotRequired[bool],
    'ex_serviceman': NotRequired[bool],
    'pwd_welcome': NotRequired[bool],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'radius_km': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'newest', 'salary_high_to_low', 'salary_low_to_high']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsNcsSuggestResponse = ModelNcsSuggestResponseDoc
JobsNcsSuggestParams = TypedDict('JobsNcsSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['job_titles', 'locations']],
    'q': Required[str],
}, total=False)

JobsNeaimsFiltersResponse = ModelNeaimsFiltersResponseDoc
JobsNeaimsFiltersParams = TypedDict('JobsNeaimsFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsNeaimsJobResponse = ModelNeaimsJobResponseDoc
JobsNeaimsJobParams = TypedDict('JobsNeaimsJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsNeaimsSearchResponse = ModelNeaimsSearchResponseDoc
JobsNeaimsSearchParams = TypedDict('JobsNeaimsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'location': NotRequired[Literal['local', 'foreign']],
    'country': NotRequired[str],
    'city': NotRequired[str],
    'job_type': NotRequired[str],
    'experience_level': NotRequired[str],
    'work_style': NotRequired[str],
    'industry': NotRequired[str],
    'currency': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

JobsNeaimsSimilarResponse = ModelNeaimsSimilarResponseDoc
JobsNeaimsSimilarParams = TypedDict('JobsNeaimsSimilarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsTaiwanjobsCodesResponse = ModelTaiwanjobsCodesResponseDoc
JobsTaiwanjobsCodesParams = TypedDict('JobsTaiwanjobsCodesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['occupation', 'location', 'industry']],
}, total=False)

JobsTaiwanjobsFiltersResponse = ModelTaiwanjobsFiltersResponseDoc
JobsTaiwanjobsFiltersParams = TypedDict('JobsTaiwanjobsFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsTaiwanjobsJobResponse = ModelTaiwanjobsJobResponseDoc
JobsTaiwanjobsJobParams = TypedDict('JobsTaiwanjobsJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'employer_id': NotRequired[str],
    'hire_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JobsTaiwanjobsSearchResponse = ModelTaiwanjobsSearchResponseDoc
JobsTaiwanjobsSearchParams = TypedDict('JobsTaiwanjobsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'cities': NotRequired[list[str]],
    'districts': NotRequired[list[str]],
    'occupations': NotRequired[list[str]],
    'salary_type': NotRequired[Literal['monthly', 'daily', 'hourly', 'piecework']],
    'min_salary': NotRequired[int],
    'special_zone': NotRequired[Literal['teenager', 'aborigine', 'foreignspouse', 'newlife', 'woman']],
    'posted_within': NotRequired[Literal['today', '3_days', '1_week', '2_weeks', '1_month']],
    'industries': NotRequired[list[str]],
    'shifts': NotRequired[list[Literal['any', 'day', 'evening', 'night', 'two_shifts', 'three_shifts', 'four_shifts_two_rotations', 'part_time']]],
    'employment_term': NotRequired[Literal['short_term', 'non_short_term']],
    'rest_days': NotRequired[Literal['two_day_weekend', 'rotating', 'company_rules', 'scheduled']],
    'education': NotRequired[list[Literal['any', 'doctorate', 'master', 'bachelor', 'associate', 'high_school', 'junior_high', 'elementary']]],
    'experience': NotRequired[Literal['none', 'required']],
    'experience_years': NotRequired[int],
    'english': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'japanese': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'taiwanese': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'hakka': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'other_language': NotRequired[str],
    'other_language_level': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'listed_company': NotRequired[bool],
    'meals': NotRequired[Literal['provided', 'not_provided']],
    'lodging': NotRequired[Literal['provided', 'not_provided']],
    'disability': NotRequired[str],
    'friendly_items': NotRequired[list[str]],
    'online_apply': NotRequired[bool],
    'source': NotRequired[Literal['all', 'full_time', 'part_time', '104', '1111', '518', 'cakeresume', 'yes123']],
    'sort': NotRequired[Literal['updated_desc', 'updated_asc', 'location', 'education_desc', 'education_asc', 'salary_type_desc', 'salary_type_asc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsTeslaJobsJobResponse = ModelTeslajobsJobResponseDoc
JobsTeslaJobsJobParams = TypedDict('JobsTeslaJobsJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsTeslaJobsListResponse = ModelTeslajobsListResponseDoc
JobsTeslaJobsListParams = TypedDict('JobsTeslaJobsListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsTyomarkkinatoriCodesResponse = ModelTyomarkkinatoriCodesResponseDoc
JobsTyomarkkinatoriCodesParams = TypedDict('JobsTyomarkkinatoriCodesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'codeset': Required[Literal['municipality', 'region', 'country', 'language', 'work_time', 'work_time_detail', 'continuity_of_work', 'employment_relationship', 'source', 'industry', 'driving_license', 'wage_principle', 'wage_range', 'temporary_duration', 'criminal_record_check', 'permit_card', 'advertiser_type', 'posting_status']],
}, total=False)

JobsTyomarkkinatoriJobResponse = ModelTyomarkkinatoriJobResponseDoc
JobsTyomarkkinatoriJobParams = TypedDict('JobsTyomarkkinatoriJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsTyomarkkinatoriOccupationsResponse = ModelTyomarkkinatoriOccupationsResponseDoc
JobsTyomarkkinatoriOccupationsParams = TypedDict('JobsTyomarkkinatoriOccupationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsTyomarkkinatoriSearchResponse = ModelTyomarkkinatoriSearchResponseDoc
JobsTyomarkkinatoriSearchParams = TypedDict('JobsTyomarkkinatoriSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'free_text_operator': NotRequired[Literal['AND', 'OR']],
    'region': NotRequired[list[Literal['01', '02', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '21']]],
    'municipality': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'foreign_countries': NotRequired[bool],
    'isco': NotRequired[list[str]],
    'work_time': NotRequired[list[Literal['01', '02']]],
    'work_time_detail': NotRequired[list[Literal['01', '02', '03', '04', '05', '06', '07', '08']]],
    'continuity_of_work': NotRequired[list[Literal['01', '02', '0201', '0202', '0203']]],
    'employment_relationship': NotRequired[list[Literal['01', '0101', '02', '03', '04']]],
    'posting_language': NotRequired[list[Literal['fi', 'sv', 'en']]],
    'work_language': NotRequired[list[str]],
    'source': NotRequired[list[Literal['TMT', 'ATMT', 'API', 'SYSTEM', 'KIPA']]],
    'official_municipality': NotRequired[list[str]],
    'published_after': NotRequired[str],
    'closes_before': NotRequired[str],
    'sort': NotRequired[Literal['LATEST', 'MOST_RELEVANT', 'CLOSING']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsUsajobsFiltersResponse = ModelUsajobsFiltersResponseDoc
JobsUsajobsFiltersParams = TypedDict('JobsUsajobsFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsUsajobsJobResponse = ModelUsajobsJobResponseDoc
JobsUsajobsJobParams = TypedDict('JobsUsajobsJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsUsajobsSearchResponse = ModelUsajobsSearchResponseDoc
JobsUsajobsSearchParams = TypedDict('JobsUsajobsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'job_title': NotRequired[list[str]],
    'location': NotRequired[list[str]],
    'radius': NotRequired[Literal[5, 10, 25, 50, 100]],
    'hiring_path': NotRequired[list[Literal['public', 'fed-competitive', 'fed-excepted', 'fed-internal-search', 'fed-transition', 'land', 'vet', 'mspouse', 'nguard', 'student', 'graduates', 'ses', 'disability', 'overseas', 'native', 'peace', 'special-authorities']]],
    'department': NotRequired[list[str]],
    'agency': NotRequired[list[str]],
    'exclude_organizations': NotRequired[bool],
    'series': NotRequired[list[str]],
    'grade': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16']]],
    'salary_min': NotRequired[int],
    'salary_max': NotRequired[int],
    'appointment_type': NotRequired[list[Literal['15317', '15318', '15319', '15320', '15321', '15322', '15323', '15326', '15327', '15328', '15522']]],
    'work_schedule': NotRequired[list[Literal['1', '2', '3', '4', '5', '6']]],
    'travel': NotRequired[list[Literal['0', '1', '2', '5', '7', '8']]],
    'security_clearance': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '7', '8']]],
    'remote': NotRequired[bool],
    'telework': NotRequired[bool],
    'relocation': NotRequired[bool],
    'supervisory': NotRequired[bool],
    'sort': NotRequired[Literal['relevance', 'startdate', 'enddate', 'jobtitle', 'salary']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsUsajobsSuggestResponse = ModelUsajobsSuggestResponseDoc
JobsUsajobsSuggestParams = TypedDict('JobsUsajobsSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['keyword', 'location', 'occupation', 'language']],
    'q': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

JobsWork24CodesResponse = ModelWork24CodesResponseDoc
JobsWork24CodesParams = TypedDict('JobsWork24CodesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['region', 'occupation', 'license', 'subway']],
    'parent': NotRequired[str],
}, total=False)

JobsWork24FiltersResponse = ModelWork24FiltersResponseDoc
JobsWork24FiltersParams = TypedDict('JobsWork24FiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsWork24JobResponse = ModelWork24JobResponseDoc
JobsWork24JobParams = TypedDict('JobsWork24JobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'info_type': NotRequired[str],
    'info_group': NotRequired[str],
}, total=False)

JobsWork24SearchResponse = ModelWork24SearchResponseDoc
JobsWork24SearchParams = TypedDict('JobsWork24SearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': NotRequired[str],
    'exclude_keyword': NotRequired[str],
    'keyword_scope': NotRequired[str],
    'occupation_codes': NotRequired[str],
    'region_codes': NotRequired[str],
    'station_codes': NotRequired[str],
    'pay_type': NotRequired[Literal['Y', 'M', 'D', 'H']],
    'min_pay': NotRequired[int],
    'max_pay': NotRequired[int],
    'career_types': NotRequired[str],
    'career_min_years': NotRequired[int],
    'career_max_years': NotRequired[int],
    'education': NotRequired[str],
    'sources': NotRequired[str],
    'employment_types': NotRequired[str],
    'contract_months': NotRequired[str],
    'company_types': NotRequired[str],
    'hire_types': NotRequired[str],
    'work_days': NotRequired[str],
    'deadline_within': NotRequired[Literal['D-0', 'D-1', 'D-3', 'W-1', 'W-2', 'M-1']],
    'deadline_from': NotRequired[str],
    'deadline_to': NotRequired[str],
    'posted_within': NotRequired[Literal['D-0', 'D-3', 'W-1', 'W-2', 'M-1']],
    'posted_from': NotRequired[str],
    'posted_to': NotRequired[str],
    'conditions': NotRequired[str],
    'meals': NotRequired[str],
    'benefits': NotRequired[str],
    'benefits_match': NotRequired[Literal['O', 'A']],
    'disability_hiring': NotRequired[str],
    'military_service': NotRequired[str],
    'license_codes': NotRequired[str],
    'required_licenses_only': NotRequired[bool],
    'languages': NotRequired[str],
    'computer_skills': NotRequired[str],
    'preferences': NotRequired[str],
    'sort': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[10, 30, 50]],
}, total=False)

JobsWorkforceaustraliaFiltersResponse = ModelWorkforceaustraliaFiltersResponseDoc
JobsWorkforceaustraliaFiltersParams = TypedDict('JobsWorkforceaustraliaFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

JobsWorkforceaustraliaInDemandResponse = ModelWorkforceaustraliaInDemandResponseDoc
JobsWorkforceaustraliaInDemandParams = TypedDict('JobsWorkforceaustraliaInDemandParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'size': NotRequired[int],
}, total=False)

JobsWorkforceaustraliaJobResponse = ModelWorkforceaustraliaJobResponseDoc
JobsWorkforceaustraliaJobParams = TypedDict('JobsWorkforceaustraliaJobParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

JobsWorkforceaustraliaOccupationsResponse = ModelWorkforceaustraliaOccupationsResponseDoc
JobsWorkforceaustraliaOccupationsParams = TypedDict('JobsWorkforceaustraliaOccupationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'industry_code': Required[Literal['111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '122', '123', '124', '125', '126', '127', '128', '129', '130', '131', '132', '133', '134', '135', '136', '137', '138']],
}, total=False)

JobsWorkforceaustraliaSearchResponse = ModelWorkforceaustraliaSearchResponseDoc
JobsWorkforceaustraliaSearchParams = TypedDict('JobsWorkforceaustraliaSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'location_codes': NotRequired[str],
    'industry_code': NotRequired[Literal['111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '122', '123', '124', '125', '126', '127', '128', '129', '130', '131', '132', '133', '134', '135', '136', '137', '138']],
    'occupation_codes': NotRequired[str],
    'tenure': NotRequired[Literal['N', 'P', 'T']],
    'work_type': NotRequired[Literal['C', 'F', 'P']],
    'salary': NotRequired[Literal['SLAA', 'SLAW', 'SLCM', 'SLHR', 'SLL1', 'SLL2', 'SLL3', 'SLL4', 'SLL5', 'SLNS']],
    'site_code': NotRequired[str],
    'job_age': NotRequired[int],
    'special_vacancy_type': NotRequired[Literal['AEC', 'DFE', 'DIN', 'FIO', 'ILR', 'NDIS', 'REM', 'RJP', 'AP', 'BO', 'CO', 'GO', 'HA', 'IN', 'WF']],
    'exclude_external': NotRequired[bool],
    'exclude_commission': NotRequired[bool],
    'apprentice': NotRequired[bool],
    'business_opportunity': NotRequired[bool],
    'commission': NotRequired[bool],
    'defence': NotRequired[bool],
    'government': NotRequired[bool],
    'harvest': NotRequired[bool],
    'indigenous': NotRequired[bool],
    'work_experience': NotRequired[bool],
    'vacancy_ids': NotRequired[str],
    'exclude_vacancy_ids': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'title_asc', 'title_desc', 'date_asc', 'date_desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsWorkforceaustraliaSuggestResponse = ModelWorkforceaustraliaSuggestResponseDoc
JobsWorkforceaustraliaSuggestParams = TypedDict('JobsWorkforceaustraliaSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

class JobsGroup:
    @overload
    def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesTextResponseParams]) -> str: ...
    @overload
    def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesDefaultParams]) -> JobsAmazonJobsCategoriesResponse: ...
    @overload
    def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobTextResponseParams]) -> str: ...
    @overload
    def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobDefaultParams]) -> JobsAmazonJobsJobResponse: ...
    @overload
    def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchTextResponseParams]) -> str: ...
    @overload
    def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchDefaultParams]) -> JobsAmazonJobsSearchResponse: ...
    @overload
    def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobTextResponseParams]) -> str: ...
    @overload
    def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobDefaultParams]) -> JobsAppleJobsJobResponse: ...
    @overload
    def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsTextResponseParams]) -> str: ...
    @overload
    def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsDefaultParams]) -> JobsAppleJobsLocationsResponse: ...
    @overload
    def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchTextResponseParams]) -> str: ...
    @overload
    def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchDefaultParams]) -> JobsAppleJobsSearchResponse: ...
    @overload
    def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdStreamParams]) -> BinaryIO: ...
    @overload
    def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdTextResponseParams]) -> str: ...
    @overload
    def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdDefaultParams]) -> JobsArbeidsplassenAdResponse: ...
    @overload
    def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersTextResponseParams]) -> str: ...
    @overload
    def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersDefaultParams]) -> JobsArbeidsplassenFiltersResponse: ...
    @overload
    def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsTextResponseParams]) -> str: ...
    @overload
    def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsDefaultParams]) -> JobsArbeidsplassenLocationsResponse: ...
    @overload
    def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchStreamParams]) -> BinaryIO: ...
    @overload
    def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchTextResponseParams]) -> str: ...
    @overload
    def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchDefaultParams]) -> JobsArbeidsplassenSearchResponse: ...
    @overload
    def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerDefaultParams]) -> JobsArbeitsagenturEmployerResponse: ...
    @overload
    def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersDefaultParams]) -> JobsArbeitsagenturFiltersResponse: ...
    @overload
    def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsDefaultParams]) -> JobsArbeitsagenturInternshipsResponse: ...
    @overload
    def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobDefaultParams]) -> JobsArbeitsagenturJobResponse: ...
    @overload
    def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsDefaultParams]) -> JobsArbeitsagenturJobsResponse: ...
    @overload
    def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsDefaultParams]) -> JobsArbeitsagenturOccupationsResponse: ...
    @overload
    def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesDefaultParams]) -> JobsArbeitsagenturPlacesResponse: ...
    @overload
    def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestDefaultParams]) -> JobsArbeitsagenturSuggestResponse: ...
    @overload
    def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersTextResponseParams]) -> str: ...
    @overload
    def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersDefaultParams]) -> JobsBuscadordeempleoFiltersResponse: ...
    @overload
    def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchStreamParams]) -> BinaryIO: ...
    @overload
    def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchTextResponseParams]) -> str: ...
    @overload
    def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchDefaultParams]) -> JobsBuscadordeempleoSearchResponse: ...
    @overload
    def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyStreamParams]) -> BinaryIO: ...
    @overload
    def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyTextResponseParams]) -> str: ...
    @overload
    def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyDefaultParams]) -> JobsBuscadordeempleoVacancyResponse: ...
    @overload
    def dpsa_circular(self, **params: Unpack[JobsDpsaCircularStreamParams]) -> BinaryIO: ...
    @overload
    def dpsa_circular(self, **params: Unpack[JobsDpsaCircularTextResponseParams]) -> str: ...
    @overload
    def dpsa_circular(self, **params: Unpack[JobsDpsaCircularDefaultParams]) -> JobsDpsaCircularResponse: ...
    @overload
    def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsStreamParams]) -> BinaryIO: ...
    @overload
    def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsTextResponseParams]) -> str: ...
    @overload
    def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsDefaultParams]) -> JobsDpsaCircularsResponse: ...
    @overload
    def dpsa_post(self, **params: Unpack[JobsDpsaPostStreamParams]) -> BinaryIO: ...
    @overload
    def dpsa_post(self, **params: Unpack[JobsDpsaPostTextResponseParams]) -> str: ...
    @overload
    def dpsa_post(self, **params: Unpack[JobsDpsaPostDefaultParams]) -> JobsDpsaPostResponse: ...
    @overload
    def dpsa_posts(self, **params: Unpack[JobsDpsaPostsStreamParams]) -> BinaryIO: ...
    @overload
    def dpsa_posts(self, **params: Unpack[JobsDpsaPostsTextResponseParams]) -> str: ...
    @overload
    def dpsa_posts(self, **params: Unpack[JobsDpsaPostsDefaultParams]) -> JobsDpsaPostsResponse: ...
    @overload
    def eures_filters(self, **params: Unpack[JobsEuresFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def eures_filters(self, **params: Unpack[JobsEuresFiltersTextResponseParams]) -> str: ...
    @overload
    def eures_filters(self, **params: Unpack[JobsEuresFiltersDefaultParams]) -> JobsEuresFiltersResponse: ...
    @overload
    def eures_job(self, **params: Unpack[JobsEuresJobStreamParams]) -> BinaryIO: ...
    @overload
    def eures_job(self, **params: Unpack[JobsEuresJobTextResponseParams]) -> str: ...
    @overload
    def eures_job(self, **params: Unpack[JobsEuresJobDefaultParams]) -> JobsEuresJobResponse: ...
    @overload
    def eures_locations(self, **params: Unpack[JobsEuresLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def eures_locations(self, **params: Unpack[JobsEuresLocationsTextResponseParams]) -> str: ...
    @overload
    def eures_locations(self, **params: Unpack[JobsEuresLocationsDefaultParams]) -> JobsEuresLocationsResponse: ...
    @overload
    def eures_occupations(self, **params: Unpack[JobsEuresOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    def eures_occupations(self, **params: Unpack[JobsEuresOccupationsTextResponseParams]) -> str: ...
    @overload
    def eures_occupations(self, **params: Unpack[JobsEuresOccupationsDefaultParams]) -> JobsEuresOccupationsResponse: ...
    @overload
    def eures_search(self, **params: Unpack[JobsEuresSearchStreamParams]) -> BinaryIO: ...
    @overload
    def eures_search(self, **params: Unpack[JobsEuresSearchTextResponseParams]) -> str: ...
    @overload
    def eures_search(self, **params: Unpack[JobsEuresSearchDefaultParams]) -> JobsEuresSearchResponse: ...
    @overload
    def eures_skills(self, **params: Unpack[JobsEuresSkillsStreamParams]) -> BinaryIO: ...
    @overload
    def eures_skills(self, **params: Unpack[JobsEuresSkillsTextResponseParams]) -> str: ...
    @overload
    def eures_skills(self, **params: Unpack[JobsEuresSkillsDefaultParams]) -> JobsEuresSkillsResponse: ...
    @overload
    def eures_stats(self, **params: Unpack[JobsEuresStatsStreamParams]) -> BinaryIO: ...
    @overload
    def eures_stats(self, **params: Unpack[JobsEuresStatsTextResponseParams]) -> str: ...
    @overload
    def eures_stats(self, **params: Unpack[JobsEuresStatsDefaultParams]) -> JobsEuresStatsResponse: ...
    @overload
    def findajob_filters(self, **params: Unpack[JobsFindajobFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def findajob_filters(self, **params: Unpack[JobsFindajobFiltersTextResponseParams]) -> str: ...
    @overload
    def findajob_filters(self, **params: Unpack[JobsFindajobFiltersDefaultParams]) -> JobsFindajobFiltersResponse: ...
    @overload
    def findajob_job(self, **params: Unpack[JobsFindajobJobStreamParams]) -> BinaryIO: ...
    @overload
    def findajob_job(self, **params: Unpack[JobsFindajobJobTextResponseParams]) -> str: ...
    @overload
    def findajob_job(self, **params: Unpack[JobsFindajobJobDefaultParams]) -> JobsFindajobJobResponse: ...
    @overload
    def findajob_locations(self, **params: Unpack[JobsFindajobLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def findajob_locations(self, **params: Unpack[JobsFindajobLocationsTextResponseParams]) -> str: ...
    @overload
    def findajob_locations(self, **params: Unpack[JobsFindajobLocationsDefaultParams]) -> JobsFindajobLocationsResponse: ...
    @overload
    def findajob_search(self, **params: Unpack[JobsFindajobSearchStreamParams]) -> BinaryIO: ...
    @overload
    def findajob_search(self, **params: Unpack[JobsFindajobSearchTextResponseParams]) -> str: ...
    @overload
    def findajob_search(self, **params: Unpack[JobsFindajobSearchDefaultParams]) -> JobsFindajobSearchResponse: ...
    @overload
    def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobTextResponseParams]) -> str: ...
    @overload
    def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobDefaultParams]) -> JobsGoogleJobsJobResponse: ...
    @overload
    def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchTextResponseParams]) -> str: ...
    @overload
    def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchDefaultParams]) -> JobsGoogleJobsSearchResponse: ...
    @overload
    def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesStreamParams]) -> BinaryIO: ...
    @overload
    def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesTextResponseParams]) -> str: ...
    @overload
    def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesDefaultParams]) -> JobsHelloworkCodesResponse: ...
    @overload
    def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersTextResponseParams]) -> str: ...
    @overload
    def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersDefaultParams]) -> JobsHelloworkFiltersResponse: ...
    @overload
    def hellowork_job(self, **params: Unpack[JobsHelloworkJobStreamParams]) -> BinaryIO: ...
    @overload
    def hellowork_job(self, **params: Unpack[JobsHelloworkJobTextResponseParams]) -> str: ...
    @overload
    def hellowork_job(self, **params: Unpack[JobsHelloworkJobDefaultParams]) -> JobsHelloworkJobResponse: ...
    @overload
    def hellowork_search(self, **params: Unpack[JobsHelloworkSearchStreamParams]) -> BinaryIO: ...
    @overload
    def hellowork_search(self, **params: Unpack[JobsHelloworkSearchTextResponseParams]) -> str: ...
    @overload
    def hellowork_search(self, **params: Unpack[JobsHelloworkSearchDefaultParams]) -> JobsHelloworkSearchResponse: ...
    @overload
    def hkies_filters(self, **params: Unpack[JobsHkiesFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def hkies_filters(self, **params: Unpack[JobsHkiesFiltersTextResponseParams]) -> str: ...
    @overload
    def hkies_filters(self, **params: Unpack[JobsHkiesFiltersDefaultParams]) -> JobsHkiesFiltersResponse: ...
    @overload
    def hkies_job(self, **params: Unpack[JobsHkiesJobStreamParams]) -> BinaryIO: ...
    @overload
    def hkies_job(self, **params: Unpack[JobsHkiesJobTextResponseParams]) -> str: ...
    @overload
    def hkies_job(self, **params: Unpack[JobsHkiesJobDefaultParams]) -> JobsHkiesJobResponse: ...
    @overload
    def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesStreamParams]) -> BinaryIO: ...
    @overload
    def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesTextResponseParams]) -> str: ...
    @overload
    def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesDefaultParams]) -> JobsHkiesJobTitlesResponse: ...
    @overload
    def hkies_search(self, **params: Unpack[JobsHkiesSearchStreamParams]) -> BinaryIO: ...
    @overload
    def hkies_search(self, **params: Unpack[JobsHkiesSearchTextResponseParams]) -> str: ...
    @overload
    def hkies_search(self, **params: Unpack[JobsHkiesSearchDefaultParams]) -> JobsHkiesSearchResponse: ...
    @overload
    def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersTextResponseParams]) -> str: ...
    @overload
    def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersDefaultParams]) -> JobsIbmJobsFiltersResponse: ...
    @overload
    def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobTextResponseParams]) -> str: ...
    @overload
    def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobDefaultParams]) -> JobsIbmJobsJobResponse: ...
    @overload
    def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchTextResponseParams]) -> str: ...
    @overload
    def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchDefaultParams]) -> JobsIbmJobsSearchResponse: ...
    @overload
    def indeed_countries(self, **params: Unpack[JobsIndeedCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def indeed_countries(self, **params: Unpack[JobsIndeedCountriesTextResponseParams]) -> str: ...
    @overload
    def indeed_countries(self, **params: Unpack[JobsIndeedCountriesDefaultParams]) -> JobsIndeedCountriesResponse: ...
    @overload
    def indeed_job(self, **params: Unpack[JobsIndeedJobStreamParams]) -> BinaryIO: ...
    @overload
    def indeed_job(self, **params: Unpack[JobsIndeedJobTextResponseParams]) -> str: ...
    @overload
    def indeed_job(self, **params: Unpack[JobsIndeedJobDefaultParams]) -> JobsIndeedJobResponse: ...
    @overload
    def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestTextResponseParams]) -> str: ...
    @overload
    def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestDefaultParams]) -> JobsIndeedLocationsSuggestResponse: ...
    @overload
    def indeed_search(self, **params: Unpack[JobsIndeedSearchStreamParams]) -> BinaryIO: ...
    @overload
    def indeed_search(self, **params: Unpack[JobsIndeedSearchTextResponseParams]) -> str: ...
    @overload
    def indeed_search(self, **params: Unpack[JobsIndeedSearchDefaultParams]) -> JobsIndeedSearchResponse: ...
    @overload
    def iskur_districts(self, **params: Unpack[JobsIskurDistrictsStreamParams]) -> BinaryIO: ...
    @overload
    def iskur_districts(self, **params: Unpack[JobsIskurDistrictsTextResponseParams]) -> str: ...
    @overload
    def iskur_districts(self, **params: Unpack[JobsIskurDistrictsDefaultParams]) -> JobsIskurDistrictsResponse: ...
    @overload
    def iskur_filters(self, **params: Unpack[JobsIskurFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def iskur_filters(self, **params: Unpack[JobsIskurFiltersTextResponseParams]) -> str: ...
    @overload
    def iskur_filters(self, **params: Unpack[JobsIskurFiltersDefaultParams]) -> JobsIskurFiltersResponse: ...
    @overload
    def iskur_job(self, **params: Unpack[JobsIskurJobStreamParams]) -> BinaryIO: ...
    @overload
    def iskur_job(self, **params: Unpack[JobsIskurJobTextResponseParams]) -> str: ...
    @overload
    def iskur_job(self, **params: Unpack[JobsIskurJobDefaultParams]) -> JobsIskurJobResponse: ...
    @overload
    def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsTextResponseParams]) -> str: ...
    @overload
    def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsDefaultParams]) -> JobsIskurOccupationsResponse: ...
    @overload
    def iskur_search(self, **params: Unpack[JobsIskurSearchStreamParams]) -> BinaryIO: ...
    @overload
    def iskur_search(self, **params: Unpack[JobsIskurSearchTextResponseParams]) -> str: ...
    @overload
    def iskur_search(self, **params: Unpack[JobsIskurSearchDefaultParams]) -> JobsIskurSearchResponse: ...
    @overload
    def jobbank_job(self, **params: Unpack[JobsJobbankJobStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_job(self, **params: Unpack[JobsJobbankJobTextResponseParams]) -> str: ...
    @overload
    def jobbank_job(self, **params: Unpack[JobsJobbankJobDefaultParams]) -> JobsJobbankJobResponse: ...
    @overload
    def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestTextResponseParams]) -> str: ...
    @overload
    def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestDefaultParams]) -> JobsJobbankJobTitlesSuggestResponse: ...
    @overload
    def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyTextResponseParams]) -> str: ...
    @overload
    def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyDefaultParams]) -> JobsJobbankJobHowToApplyResponse: ...
    @overload
    def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestTextResponseParams]) -> str: ...
    @overload
    def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestDefaultParams]) -> JobsJobbankLocationsSuggestResponse: ...
    @overload
    def jobbank_search(self, **params: Unpack[JobsJobbankSearchStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_search(self, **params: Unpack[JobsJobbankSearchTextResponseParams]) -> str: ...
    @overload
    def jobbank_search(self, **params: Unpack[JobsJobbankSearchDefaultParams]) -> JobsJobbankSearchResponse: ...
    @overload
    def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsTextResponseParams]) -> str: ...
    @overload
    def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsDefaultParams]) -> JobsJobbankSearchFacetsResponse: ...
    @overload
    def jobroom_job(self, **params: Unpack[JobsJobroomJobStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_job(self, **params: Unpack[JobsJobroomJobTextResponseParams]) -> str: ...
    @overload
    def jobroom_job(self, **params: Unpack[JobsJobroomJobDefaultParams]) -> JobsJobroomJobResponse: ...
    @overload
    def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestTextResponseParams]) -> str: ...
    @overload
    def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestDefaultParams]) -> JobsJobroomLocalitiesSuggestResponse: ...
    @overload
    def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsTextResponseParams]) -> str: ...
    @overload
    def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsDefaultParams]) -> JobsJobroomOccupationLabelsResponse: ...
    @overload
    def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestTextResponseParams]) -> str: ...
    @overload
    def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestDefaultParams]) -> JobsJobroomOccupationsSuggestResponse: ...
    @overload
    def jobroom_search(self, **params: Unpack[JobsJobroomSearchStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_search(self, **params: Unpack[JobsJobroomSearchTextResponseParams]) -> str: ...
    @overload
    def jobroom_search(self, **params: Unpack[JobsJobroomSearchDefaultParams]) -> JobsJobroomSearchResponse: ...
    @overload
    def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersTextResponseParams]) -> str: ...
    @overload
    def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersDefaultParams]) -> JobsJobroomSearchFiltersResponse: ...
    @overload
    def ashby_board(self, **params: Unpack[JobsAshbyBoardStreamParams]) -> BinaryIO: ...
    @overload
    def ashby_board(self, **params: Unpack[JobsAshbyBoardTextResponseParams]) -> str: ...
    @overload
    def ashby_board(self, **params: Unpack[JobsAshbyBoardDefaultParams]) -> JobsAshbyBoardResponse: ...
    @overload
    def company_search(self, **params: Unpack[JobsCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    def company_search(self, **params: Unpack[JobsCompanySearchTextResponseParams]) -> str: ...
    @overload
    def company_search(self, **params: Unpack[JobsCompanySearchDefaultParams]) -> JobsCompanySearchResponse: ...
    @overload
    def eightfold_board(self, **params: Unpack[JobsEightfoldBoardStreamParams]) -> BinaryIO: ...
    @overload
    def eightfold_board(self, **params: Unpack[JobsEightfoldBoardTextResponseParams]) -> str: ...
    @overload
    def eightfold_board(self, **params: Unpack[JobsEightfoldBoardDefaultParams]) -> JobsEightfoldBoardResponse: ...
    @overload
    def eightfold_job(self, **params: Unpack[JobsEightfoldJobStreamParams]) -> BinaryIO: ...
    @overload
    def eightfold_job(self, **params: Unpack[JobsEightfoldJobTextResponseParams]) -> str: ...
    @overload
    def eightfold_job(self, **params: Unpack[JobsEightfoldJobDefaultParams]) -> JobsEightfoldJobResponse: ...
    @overload
    def gem_board(self, **params: Unpack[JobsGemBoardStreamParams]) -> BinaryIO: ...
    @overload
    def gem_board(self, **params: Unpack[JobsGemBoardTextResponseParams]) -> str: ...
    @overload
    def gem_board(self, **params: Unpack[JobsGemBoardDefaultParams]) -> JobsGemBoardResponse: ...
    @overload
    def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardStreamParams]) -> BinaryIO: ...
    @overload
    def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardTextResponseParams]) -> str: ...
    @overload
    def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardDefaultParams]) -> JobsGreenhouseBoardResponse: ...
    @overload
    def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobStreamParams]) -> BinaryIO: ...
    @overload
    def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobTextResponseParams]) -> str: ...
    @overload
    def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobDefaultParams]) -> JobsGreenhouseJobResponse: ...
    @overload
    def gupy_board(self, **params: Unpack[JobsGupyBoardStreamParams]) -> BinaryIO: ...
    @overload
    def gupy_board(self, **params: Unpack[JobsGupyBoardTextResponseParams]) -> str: ...
    @overload
    def gupy_board(self, **params: Unpack[JobsGupyBoardDefaultParams]) -> JobsGupyBoardResponse: ...
    @overload
    def gupy_job(self, **params: Unpack[JobsGupyJobStreamParams]) -> BinaryIO: ...
    @overload
    def gupy_job(self, **params: Unpack[JobsGupyJobTextResponseParams]) -> str: ...
    @overload
    def gupy_job(self, **params: Unpack[JobsGupyJobDefaultParams]) -> JobsGupyJobResponse: ...
    @overload
    def hiring_signals(self, **params: Unpack[JobsHiringSignalsStreamParams]) -> BinaryIO: ...
    @overload
    def hiring_signals(self, **params: Unpack[JobsHiringSignalsTextResponseParams]) -> str: ...
    @overload
    def hiring_signals(self, **params: Unpack[JobsHiringSignalsDefaultParams]) -> JobsHiringSignalsResponse: ...
    @overload
    def icims_board(self, **params: Unpack[JobsIcimsBoardStreamParams]) -> BinaryIO: ...
    @overload
    def icims_board(self, **params: Unpack[JobsIcimsBoardTextResponseParams]) -> str: ...
    @overload
    def icims_board(self, **params: Unpack[JobsIcimsBoardDefaultParams]) -> JobsIcimsBoardResponse: ...
    @overload
    def icims_job(self, **params: Unpack[JobsIcimsJobStreamParams]) -> BinaryIO: ...
    @overload
    def icims_job(self, **params: Unpack[JobsIcimsJobTextResponseParams]) -> str: ...
    @overload
    def icims_job(self, **params: Unpack[JobsIcimsJobDefaultParams]) -> JobsIcimsJobResponse: ...
    @overload
    def lever_posting(self, **params: Unpack[JobsLeverPostingStreamParams]) -> BinaryIO: ...
    @overload
    def lever_posting(self, **params: Unpack[JobsLeverPostingTextResponseParams]) -> str: ...
    @overload
    def lever_posting(self, **params: Unpack[JobsLeverPostingDefaultParams]) -> JobsLeverPostingResponse: ...
    @overload
    def lever_postings(self, **params: Unpack[JobsLeverPostingsStreamParams]) -> BinaryIO: ...
    @overload
    def lever_postings(self, **params: Unpack[JobsLeverPostingsTextResponseParams]) -> str: ...
    @overload
    def lever_postings(self, **params: Unpack[JobsLeverPostingsDefaultParams]) -> JobsLeverPostingsResponse: ...
    @overload
    def oracle_board(self, **params: Unpack[JobsOracleBoardStreamParams]) -> BinaryIO: ...
    @overload
    def oracle_board(self, **params: Unpack[JobsOracleBoardTextResponseParams]) -> str: ...
    @overload
    def oracle_board(self, **params: Unpack[JobsOracleBoardDefaultParams]) -> JobsOracleBoardResponse: ...
    @overload
    def oracle_job(self, **params: Unpack[JobsOracleJobStreamParams]) -> BinaryIO: ...
    @overload
    def oracle_job(self, **params: Unpack[JobsOracleJobTextResponseParams]) -> str: ...
    @overload
    def oracle_job(self, **params: Unpack[JobsOracleJobDefaultParams]) -> JobsOracleJobResponse: ...
    @overload
    def personio_feed(self, **params: Unpack[JobsPersonioFeedStreamParams]) -> BinaryIO: ...
    @overload
    def personio_feed(self, **params: Unpack[JobsPersonioFeedTextResponseParams]) -> str: ...
    @overload
    def personio_feed(self, **params: Unpack[JobsPersonioFeedDefaultParams]) -> JobsPersonioFeedResponse: ...
    @overload
    def phenom_board(self, **params: Unpack[JobsPhenomBoardStreamParams]) -> BinaryIO: ...
    @overload
    def phenom_board(self, **params: Unpack[JobsPhenomBoardTextResponseParams]) -> str: ...
    @overload
    def phenom_board(self, **params: Unpack[JobsPhenomBoardDefaultParams]) -> JobsPhenomBoardResponse: ...
    @overload
    def phenom_job(self, **params: Unpack[JobsPhenomJobStreamParams]) -> BinaryIO: ...
    @overload
    def phenom_job(self, **params: Unpack[JobsPhenomJobTextResponseParams]) -> str: ...
    @overload
    def phenom_job(self, **params: Unpack[JobsPhenomJobDefaultParams]) -> JobsPhenomJobResponse: ...
    @overload
    def pinpoint_board(self, **params: Unpack[JobsPinpointBoardStreamParams]) -> BinaryIO: ...
    @overload
    def pinpoint_board(self, **params: Unpack[JobsPinpointBoardTextResponseParams]) -> str: ...
    @overload
    def pinpoint_board(self, **params: Unpack[JobsPinpointBoardDefaultParams]) -> JobsPinpointBoardResponse: ...
    @overload
    def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferStreamParams]) -> BinaryIO: ...
    @overload
    def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferTextResponseParams]) -> str: ...
    @overload
    def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferDefaultParams]) -> JobsRecruiteeOfferResponse: ...
    @overload
    def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersStreamParams]) -> BinaryIO: ...
    @overload
    def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersTextResponseParams]) -> str: ...
    @overload
    def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersDefaultParams]) -> JobsRecruiteeOffersResponse: ...
    @overload
    def rippling_board(self, **params: Unpack[JobsRipplingBoardStreamParams]) -> BinaryIO: ...
    @overload
    def rippling_board(self, **params: Unpack[JobsRipplingBoardTextResponseParams]) -> str: ...
    @overload
    def rippling_board(self, **params: Unpack[JobsRipplingBoardDefaultParams]) -> JobsRipplingBoardResponse: ...
    @overload
    def rippling_job(self, **params: Unpack[JobsRipplingJobStreamParams]) -> BinaryIO: ...
    @overload
    def rippling_job(self, **params: Unpack[JobsRipplingJobTextResponseParams]) -> str: ...
    @overload
    def rippling_job(self, **params: Unpack[JobsRipplingJobDefaultParams]) -> JobsRipplingJobResponse: ...
    @overload
    def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingStreamParams]) -> BinaryIO: ...
    @overload
    def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingTextResponseParams]) -> str: ...
    @overload
    def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingDefaultParams]) -> JobsSmartrecruitersPostingResponse: ...
    @overload
    def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsStreamParams]) -> BinaryIO: ...
    @overload
    def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsTextResponseParams]) -> str: ...
    @overload
    def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsDefaultParams]) -> JobsSmartrecruitersPostingsResponse: ...
    @overload
    def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsStreamParams]) -> BinaryIO: ...
    @overload
    def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsTextResponseParams]) -> str: ...
    @overload
    def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsDefaultParams]) -> JobsTeamtailorJobsResponse: ...
    @overload
    def ukg_board(self, **params: Unpack[JobsUkgBoardStreamParams]) -> BinaryIO: ...
    @overload
    def ukg_board(self, **params: Unpack[JobsUkgBoardTextResponseParams]) -> str: ...
    @overload
    def ukg_board(self, **params: Unpack[JobsUkgBoardDefaultParams]) -> JobsUkgBoardResponse: ...
    @overload
    def workable_posting(self, **params: Unpack[JobsWorkablePostingStreamParams]) -> BinaryIO: ...
    @overload
    def workable_posting(self, **params: Unpack[JobsWorkablePostingTextResponseParams]) -> str: ...
    @overload
    def workable_posting(self, **params: Unpack[JobsWorkablePostingDefaultParams]) -> JobsWorkablePostingResponse: ...
    @overload
    def workable_postings(self, **params: Unpack[JobsWorkablePostingsStreamParams]) -> BinaryIO: ...
    @overload
    def workable_postings(self, **params: Unpack[JobsWorkablePostingsTextResponseParams]) -> str: ...
    @overload
    def workable_postings(self, **params: Unpack[JobsWorkablePostingsDefaultParams]) -> JobsWorkablePostingsResponse: ...
    @overload
    def workday_board(self, **params: Unpack[JobsWorkdayBoardStreamParams]) -> BinaryIO: ...
    @overload
    def workday_board(self, **params: Unpack[JobsWorkdayBoardTextResponseParams]) -> str: ...
    @overload
    def workday_board(self, **params: Unpack[JobsWorkdayBoardDefaultParams]) -> JobsWorkdayBoardResponse: ...
    @overload
    def workday_job(self, **params: Unpack[JobsWorkdayJobStreamParams]) -> BinaryIO: ...
    @overload
    def workday_job(self, **params: Unpack[JobsWorkdayJobTextResponseParams]) -> str: ...
    @overload
    def workday_job(self, **params: Unpack[JobsWorkdayJobDefaultParams]) -> JobsWorkdayJobResponse: ...
    @overload
    def jobtech_ad(self, **params: Unpack[JobsJobtechAdStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_ad(self, **params: Unpack[JobsJobtechAdTextResponseParams]) -> str: ...
    @overload
    def jobtech_ad(self, **params: Unpack[JobsJobtechAdDefaultParams]) -> JobsJobtechAdResponse: ...
    @overload
    def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteTextResponseParams]) -> str: ...
    @overload
    def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteDefaultParams]) -> JobsJobtechCompleteResponse: ...
    @overload
    def jobtech_search(self, **params: Unpack[JobsJobtechSearchStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_search(self, **params: Unpack[JobsJobtechSearchTextResponseParams]) -> str: ...
    @overload
    def jobtech_search(self, **params: Unpack[JobsJobtechSearchDefaultParams]) -> JobsJobtechSearchResponse: ...
    @overload
    def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteTextResponseParams]) -> str: ...
    @overload
    def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteDefaultParams]) -> JobsJobtechTaxonomyAutocompleteResponse: ...
    @overload
    def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsTextResponseParams]) -> str: ...
    @overload
    def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsDefaultParams]) -> JobsJobtechTaxonomyConceptsResponse: ...
    @overload
    def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesTextResponseParams]) -> str: ...
    @overload
    def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesDefaultParams]) -> JobsJobtechTaxonomyTypesResponse: ...
    @overload
    def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsTextResponseParams]) -> str: ...
    @overload
    def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsDefaultParams]) -> JobsJobtechTaxonomyVersionsResponse: ...
    @overload
    def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesStreamParams]) -> BinaryIO: ...
    @overload
    def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesTextResponseParams]) -> str: ...
    @overload
    def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesDefaultParams]) -> JobsKarirhubCodesResponse: ...
    @overload
    def karirhub_search(self, **params: Unpack[JobsKarirhubSearchStreamParams]) -> BinaryIO: ...
    @overload
    def karirhub_search(self, **params: Unpack[JobsKarirhubSearchTextResponseParams]) -> str: ...
    @overload
    def karirhub_search(self, **params: Unpack[JobsKarirhubSearchDefaultParams]) -> JobsKarirhubSearchResponse: ...
    @overload
    def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsStreamParams]) -> BinaryIO: ...
    @overload
    def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsTextResponseParams]) -> str: ...
    @overload
    def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsDefaultParams]) -> JobsKarirhubSkillsResponse: ...
    @overload
    def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyStreamParams]) -> BinaryIO: ...
    @overload
    def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyTextResponseParams]) -> str: ...
    @overload
    def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyDefaultParams]) -> JobsKarirhubVacancyResponse: ...
    @overload
    def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobTextResponseParams]) -> str: ...
    @overload
    def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobDefaultParams]) -> JobsMetaJobsJobResponse: ...
    @overload
    def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListStreamParams]) -> BinaryIO: ...
    @overload
    def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListTextResponseParams]) -> str: ...
    @overload
    def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListDefaultParams]) -> JobsMetaJobsListResponse: ...
    @overload
    def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchTextResponseParams]) -> str: ...
    @overload
    def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchDefaultParams]) -> JobsMetaJobsSearchResponse: ...
    @overload
    def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsTextResponseParams]) -> str: ...
    @overload
    def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsDefaultParams]) -> JobsMpsvCodelistsResponse: ...
    @overload
    def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsTextResponseParams]) -> str: ...
    @overload
    def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsDefaultParams]) -> JobsMpsvDistrictsResponse: ...
    @overload
    def mpsv_job(self, **params: Unpack[JobsMpsvJobStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_job(self, **params: Unpack[JobsMpsvJobTextResponseParams]) -> str: ...
    @overload
    def mpsv_job(self, **params: Unpack[JobsMpsvJobDefaultParams]) -> JobsMpsvJobResponse: ...
    @overload
    def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesTextResponseParams]) -> str: ...
    @overload
    def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesDefaultParams]) -> JobsMpsvMunicipalitiesResponse: ...
    @overload
    def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsTextResponseParams]) -> str: ...
    @overload
    def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsDefaultParams]) -> JobsMpsvRegionsResponse: ...
    @overload
    def mpsv_search(self, **params: Unpack[JobsMpsvSearchStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_search(self, **params: Unpack[JobsMpsvSearchTextResponseParams]) -> str: ...
    @overload
    def mpsv_search(self, **params: Unpack[JobsMpsvSearchDefaultParams]) -> JobsMpsvSearchResponse: ...
    @overload
    def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchDefaultParams]) -> JobsMycareersfutureCompaniesSearchResponse: ...
    @overload
    def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyDefaultParams]) -> JobsMycareersfutureCompanyResponse: ...
    @overload
    def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsDefaultParams]) -> JobsMycareersfutureCompanyJobsResponse: ...
    @overload
    def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobDefaultParams]) -> JobsMycareersfutureJobResponse: ...
    @overload
    def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestDefaultParams]) -> JobsMycareersfutureJobTitlesSuggestResponse: ...
    @overload
    def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchDefaultParams]) -> JobsMycareersfutureSearchResponse: ...
    @overload
    def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersDefaultParams]) -> JobsMycareersfutureSearchFiltersResponse: ...
    @overload
    def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestDefaultParams]) -> JobsMycareersfutureSkillsSuggestResponse: ...
    @overload
    def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersTextResponseParams]) -> str: ...
    @overload
    def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersDefaultParams]) -> JobsMymsdFiltersResponse: ...
    @overload
    def mymsd_job(self, **params: Unpack[JobsMymsdJobStreamParams]) -> BinaryIO: ...
    @overload
    def mymsd_job(self, **params: Unpack[JobsMymsdJobTextResponseParams]) -> str: ...
    @overload
    def mymsd_job(self, **params: Unpack[JobsMymsdJobDefaultParams]) -> JobsMymsdJobResponse: ...
    @overload
    def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsTextResponseParams]) -> str: ...
    @overload
    def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsDefaultParams]) -> JobsMymsdLocationsResponse: ...
    @overload
    def mymsd_search(self, **params: Unpack[JobsMymsdSearchStreamParams]) -> BinaryIO: ...
    @overload
    def mymsd_search(self, **params: Unpack[JobsMymsdSearchTextResponseParams]) -> str: ...
    @overload
    def mymsd_search(self, **params: Unpack[JobsMymsdSearchDefaultParams]) -> JobsMymsdSearchResponse: ...
    @overload
    def ncs_filters(self, **params: Unpack[JobsNcsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_filters(self, **params: Unpack[JobsNcsFiltersTextResponseParams]) -> str: ...
    @overload
    def ncs_filters(self, **params: Unpack[JobsNcsFiltersDefaultParams]) -> JobsNcsFiltersResponse: ...
    @overload
    def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasTextResponseParams]) -> str: ...
    @overload
    def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasDefaultParams]) -> JobsNcsFunctionalAreasResponse: ...
    @overload
    def ncs_international(self, **params: Unpack[JobsNcsInternationalStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_international(self, **params: Unpack[JobsNcsInternationalTextResponseParams]) -> str: ...
    @overload
    def ncs_international(self, **params: Unpack[JobsNcsInternationalDefaultParams]) -> JobsNcsInternationalResponse: ...
    @overload
    def ncs_job(self, **params: Unpack[JobsNcsJobStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_job(self, **params: Unpack[JobsNcsJobTextResponseParams]) -> str: ...
    @overload
    def ncs_job(self, **params: Unpack[JobsNcsJobDefaultParams]) -> JobsNcsJobResponse: ...
    @overload
    def ncs_search(self, **params: Unpack[JobsNcsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_search(self, **params: Unpack[JobsNcsSearchTextResponseParams]) -> str: ...
    @overload
    def ncs_search(self, **params: Unpack[JobsNcsSearchDefaultParams]) -> JobsNcsSearchResponse: ...
    @overload
    def ncs_suggest(self, **params: Unpack[JobsNcsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_suggest(self, **params: Unpack[JobsNcsSuggestTextResponseParams]) -> str: ...
    @overload
    def ncs_suggest(self, **params: Unpack[JobsNcsSuggestDefaultParams]) -> JobsNcsSuggestResponse: ...
    @overload
    def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersTextResponseParams]) -> str: ...
    @overload
    def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersDefaultParams]) -> JobsNeaimsFiltersResponse: ...
    @overload
    def neaims_job(self, **params: Unpack[JobsNeaimsJobStreamParams]) -> BinaryIO: ...
    @overload
    def neaims_job(self, **params: Unpack[JobsNeaimsJobTextResponseParams]) -> str: ...
    @overload
    def neaims_job(self, **params: Unpack[JobsNeaimsJobDefaultParams]) -> JobsNeaimsJobResponse: ...
    @overload
    def neaims_search(self, **params: Unpack[JobsNeaimsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def neaims_search(self, **params: Unpack[JobsNeaimsSearchTextResponseParams]) -> str: ...
    @overload
    def neaims_search(self, **params: Unpack[JobsNeaimsSearchDefaultParams]) -> JobsNeaimsSearchResponse: ...
    @overload
    def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarTextResponseParams]) -> str: ...
    @overload
    def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarDefaultParams]) -> JobsNeaimsSimilarResponse: ...
    @overload
    def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesStreamParams]) -> BinaryIO: ...
    @overload
    def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesTextResponseParams]) -> str: ...
    @overload
    def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesDefaultParams]) -> JobsTaiwanjobsCodesResponse: ...
    @overload
    def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersTextResponseParams]) -> str: ...
    @overload
    def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersDefaultParams]) -> JobsTaiwanjobsFiltersResponse: ...
    @overload
    def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobTextResponseParams]) -> str: ...
    @overload
    def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobDefaultParams]) -> JobsTaiwanjobsJobResponse: ...
    @overload
    def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchTextResponseParams]) -> str: ...
    @overload
    def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchDefaultParams]) -> JobsTaiwanjobsSearchResponse: ...
    @overload
    def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobTextResponseParams]) -> str: ...
    @overload
    def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobDefaultParams]) -> JobsTeslaJobsJobResponse: ...
    @overload
    def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListStreamParams]) -> BinaryIO: ...
    @overload
    def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListTextResponseParams]) -> str: ...
    @overload
    def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListDefaultParams]) -> JobsTeslaJobsListResponse: ...
    @overload
    def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesStreamParams]) -> BinaryIO: ...
    @overload
    def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesTextResponseParams]) -> str: ...
    @overload
    def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesDefaultParams]) -> JobsTyomarkkinatoriCodesResponse: ...
    @overload
    def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobStreamParams]) -> BinaryIO: ...
    @overload
    def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobTextResponseParams]) -> str: ...
    @overload
    def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobDefaultParams]) -> JobsTyomarkkinatoriJobResponse: ...
    @overload
    def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsTextResponseParams]) -> str: ...
    @overload
    def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsDefaultParams]) -> JobsTyomarkkinatoriOccupationsResponse: ...
    @overload
    def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchStreamParams]) -> BinaryIO: ...
    @overload
    def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchTextResponseParams]) -> str: ...
    @overload
    def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchDefaultParams]) -> JobsTyomarkkinatoriSearchResponse: ...
    @overload
    def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersTextResponseParams]) -> str: ...
    @overload
    def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersDefaultParams]) -> JobsUsajobsFiltersResponse: ...
    @overload
    def usajobs_job(self, **params: Unpack[JobsUsajobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def usajobs_job(self, **params: Unpack[JobsUsajobsJobTextResponseParams]) -> str: ...
    @overload
    def usajobs_job(self, **params: Unpack[JobsUsajobsJobDefaultParams]) -> JobsUsajobsJobResponse: ...
    @overload
    def usajobs_search(self, **params: Unpack[JobsUsajobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def usajobs_search(self, **params: Unpack[JobsUsajobsSearchTextResponseParams]) -> str: ...
    @overload
    def usajobs_search(self, **params: Unpack[JobsUsajobsSearchDefaultParams]) -> JobsUsajobsSearchResponse: ...
    @overload
    def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestTextResponseParams]) -> str: ...
    @overload
    def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestDefaultParams]) -> JobsUsajobsSuggestResponse: ...
    @overload
    def work24_codes(self, **params: Unpack[JobsWork24CodesStreamParams]) -> BinaryIO: ...
    @overload
    def work24_codes(self, **params: Unpack[JobsWork24CodesTextResponseParams]) -> str: ...
    @overload
    def work24_codes(self, **params: Unpack[JobsWork24CodesDefaultParams]) -> JobsWork24CodesResponse: ...
    @overload
    def work24_filters(self, **params: Unpack[JobsWork24FiltersStreamParams]) -> BinaryIO: ...
    @overload
    def work24_filters(self, **params: Unpack[JobsWork24FiltersTextResponseParams]) -> str: ...
    @overload
    def work24_filters(self, **params: Unpack[JobsWork24FiltersDefaultParams]) -> JobsWork24FiltersResponse: ...
    @overload
    def work24_job(self, **params: Unpack[JobsWork24JobStreamParams]) -> BinaryIO: ...
    @overload
    def work24_job(self, **params: Unpack[JobsWork24JobTextResponseParams]) -> str: ...
    @overload
    def work24_job(self, **params: Unpack[JobsWork24JobDefaultParams]) -> JobsWork24JobResponse: ...
    @overload
    def work24_search(self, **params: Unpack[JobsWork24SearchStreamParams]) -> BinaryIO: ...
    @overload
    def work24_search(self, **params: Unpack[JobsWork24SearchTextResponseParams]) -> str: ...
    @overload
    def work24_search(self, **params: Unpack[JobsWork24SearchDefaultParams]) -> JobsWork24SearchResponse: ...
    @overload
    def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersDefaultParams]) -> JobsWorkforceaustraliaFiltersResponse: ...
    @overload
    def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandDefaultParams]) -> JobsWorkforceaustraliaInDemandResponse: ...
    @overload
    def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobDefaultParams]) -> JobsWorkforceaustraliaJobResponse: ...
    @overload
    def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsDefaultParams]) -> JobsWorkforceaustraliaOccupationsResponse: ...
    @overload
    def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchDefaultParams]) -> JobsWorkforceaustraliaSearchResponse: ...
    @overload
    def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestDefaultParams]) -> JobsWorkforceaustraliaSuggestResponse: ...

OperationId = Literal[
    'amazon-jobs-categories',
    'amazon-jobs-job',
    'amazon-jobs-search',
    'apple-jobs-job',
    'apple-jobs-locations',
    'apple-jobs-search',
    'arbeidsplassen-ad',
    'arbeidsplassen-filters',
    'arbeidsplassen-locations',
    'arbeidsplassen-search',
    'arbeitsagentur-employer',
    'arbeitsagentur-filters',
    'arbeitsagentur-internships',
    'arbeitsagentur-job',
    'arbeitsagentur-jobs',
    'arbeitsagentur-occupations',
    'arbeitsagentur-places',
    'arbeitsagentur-suggest',
    'buscadordeempleo-filters',
    'buscadordeempleo-search',
    'buscadordeempleo-vacancy',
    'dpsa-circular',
    'dpsa-circulars',
    'dpsa-post',
    'dpsa-posts',
    'eures-filters',
    'eures-job',
    'eures-locations',
    'eures-occupations',
    'eures-search',
    'eures-skills',
    'eures-stats',
    'findajob-filters',
    'findajob-job',
    'findajob-locations',
    'findajob-search',
    'google-jobs-job',
    'google-jobs-search',
    'hellowork-codes',
    'hellowork-filters',
    'hellowork-job',
    'hellowork-search',
    'hkies-filters',
    'hkies-job',
    'hkies-job-titles',
    'hkies-search',
    'ibm-jobs-filters',
    'ibm-jobs-job',
    'ibm-jobs-search',
    'indeed-countries',
    'indeed-job',
    'indeed-locations-suggest',
    'indeed-search',
    'iskur-districts',
    'iskur-filters',
    'iskur-job',
    'iskur-occupations',
    'iskur-search',
    'jobbank-job',
    'jobbank-job-titles-suggest',
    'jobbank-job-how-to-apply',
    'jobbank-locations-suggest',
    'jobbank-search',
    'jobbank-search-facets',
    'jobroom-job',
    'jobroom-localities-suggest',
    'jobroom-occupation-labels',
    'jobroom-occupations-suggest',
    'jobroom-search',
    'jobroom-search-filters',
    'jobs-ashby-board',
    'jobs-company-search',
    'jobs-eightfold-board',
    'jobs-eightfold-job',
    'jobs-gem-board',
    'jobs-greenhouse-board',
    'jobs-greenhouse-job',
    'jobs-gupy-board',
    'jobs-gupy-job',
    'jobs-hiring-signals',
    'jobs-icims-board',
    'jobs-icims-job',
    'jobs-lever-posting',
    'jobs-lever-postings',
    'jobs-oracle-board',
    'jobs-oracle-job',
    'jobs-personio-feed',
    'jobs-phenom-board',
    'jobs-phenom-job',
    'jobs-pinpoint-board',
    'jobs-recruitee-offer',
    'jobs-recruitee-offers',
    'jobs-rippling-board',
    'jobs-rippling-job',
    'jobs-smartrecruiters-posting',
    'jobs-smartrecruiters-postings',
    'jobs-teamtailor-jobs',
    'jobs-ukg-board',
    'jobs-workable-posting',
    'jobs-workable-postings',
    'jobs-workday-board',
    'jobs-workday-job',
    'jobtech-ad',
    'jobtech-complete',
    'jobtech-search',
    'jobtech-taxonomy-autocomplete',
    'jobtech-taxonomy-concepts',
    'jobtech-taxonomy-types',
    'jobtech-taxonomy-versions',
    'karirhub-codes',
    'karirhub-search',
    'karirhub-skills',
    'karirhub-vacancy',
    'meta-jobs-job',
    'meta-jobs-list',
    'meta-jobs-search',
    'mpsv-codelists',
    'mpsv-districts',
    'mpsv-job',
    'mpsv-municipalities',
    'mpsv-regions',
    'mpsv-search',
    'mycareersfuture-companies-search',
    'mycareersfuture-company',
    'mycareersfuture-company-jobs',
    'mycareersfuture-job',
    'mycareersfuture-job-titles-suggest',
    'mycareersfuture-search',
    'mycareersfuture-search-filters',
    'mycareersfuture-skills-suggest',
    'mymsd-filters',
    'mymsd-job',
    'mymsd-locations',
    'mymsd-search',
    'ncs-filters',
    'ncs-functional-areas',
    'ncs-international',
    'ncs-job',
    'ncs-search',
    'ncs-suggest',
    'neaims-filters',
    'neaims-job',
    'neaims-search',
    'neaims-similar',
    'taiwanjobs-codes',
    'taiwanjobs-filters',
    'taiwanjobs-job',
    'taiwanjobs-search',
    'tesla-jobs-job',
    'tesla-jobs-list',
    'tyomarkkinatori-codes',
    'tyomarkkinatori-job',
    'tyomarkkinatori-occupations',
    'tyomarkkinatori-search',
    'usajobs-filters',
    'usajobs-job',
    'usajobs-search',
    'usajobs-suggest',
    'work24-codes',
    'work24-filters',
    'work24-job',
    'work24-search',
    'workforceaustralia-filters',
    'workforceaustralia-in-demand',
    'workforceaustralia-job',
    'workforceaustralia-occupations',
    'workforceaustralia-search',
    'workforceaustralia-suggest',
]

class CrawloraClient:
    jobs: JobsGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-jobs-categories'],
        params: JobsAmazonJobsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAmazonJobsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-jobs-job'],
        params: JobsAmazonJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAmazonJobsJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['amazon-jobs-search'],
        params: JobsAmazonJobsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAmazonJobsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-jobs-job'],
        params: JobsAppleJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAppleJobsJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-jobs-locations'],
        params: JobsAppleJobsLocationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAppleJobsLocationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-jobs-search'],
        params: JobsAppleJobsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAppleJobsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeidsplassen-ad'],
        params: JobsArbeidsplassenAdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeidsplassenAdResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeidsplassen-filters'],
        params: JobsArbeidsplassenFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeidsplassenFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeidsplassen-locations'],
        params: JobsArbeidsplassenLocationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeidsplassenLocationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeidsplassen-search'],
        params: JobsArbeidsplassenSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeidsplassenSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeitsagentur-employer'],
        params: JobsArbeitsagenturEmployerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturEmployerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeitsagentur-filters'],
        params: JobsArbeitsagenturFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeitsagentur-internships'],
        params: JobsArbeitsagenturInternshipsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturInternshipsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeitsagentur-job'],
        params: JobsArbeitsagenturJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeitsagentur-jobs'],
        params: JobsArbeitsagenturJobsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturJobsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeitsagentur-occupations'],
        params: JobsArbeitsagenturOccupationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturOccupationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeitsagentur-places'],
        params: JobsArbeitsagenturPlacesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturPlacesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['arbeitsagentur-suggest'],
        params: JobsArbeitsagenturSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['buscadordeempleo-filters'],
        params: JobsBuscadordeempleoFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsBuscadordeempleoFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['buscadordeempleo-search'],
        params: JobsBuscadordeempleoSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsBuscadordeempleoSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['buscadordeempleo-vacancy'],
        params: JobsBuscadordeempleoVacancyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsBuscadordeempleoVacancyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dpsa-circular'],
        params: JobsDpsaCircularParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsDpsaCircularResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dpsa-circulars'],
        params: JobsDpsaCircularsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsDpsaCircularsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dpsa-post'],
        params: JobsDpsaPostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsDpsaPostResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dpsa-posts'],
        params: JobsDpsaPostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsDpsaPostsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eures-filters'],
        params: JobsEuresFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eures-job'],
        params: JobsEuresJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eures-locations'],
        params: JobsEuresLocationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresLocationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eures-occupations'],
        params: JobsEuresOccupationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresOccupationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eures-search'],
        params: JobsEuresSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eures-skills'],
        params: JobsEuresSkillsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresSkillsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['eures-stats'],
        params: JobsEuresStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['findajob-filters'],
        params: JobsFindajobFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsFindajobFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['findajob-job'],
        params: JobsFindajobJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsFindajobJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['findajob-locations'],
        params: JobsFindajobLocationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsFindajobLocationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['findajob-search'],
        params: JobsFindajobSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsFindajobSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['google-jobs-job'],
        params: JobsGoogleJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGoogleJobsJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['google-jobs-search'],
        params: JobsGoogleJobsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGoogleJobsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hellowork-codes'],
        params: JobsHelloworkCodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHelloworkCodesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hellowork-filters'],
        params: JobsHelloworkFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHelloworkFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hellowork-job'],
        params: JobsHelloworkJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHelloworkJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hellowork-search'],
        params: JobsHelloworkSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHelloworkSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hkies-filters'],
        params: JobsHkiesFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHkiesFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hkies-job'],
        params: JobsHkiesJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHkiesJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hkies-job-titles'],
        params: JobsHkiesJobTitlesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHkiesJobTitlesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hkies-search'],
        params: JobsHkiesSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHkiesSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ibm-jobs-filters'],
        params: JobsIbmJobsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIbmJobsFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ibm-jobs-job'],
        params: JobsIbmJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIbmJobsJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ibm-jobs-search'],
        params: JobsIbmJobsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIbmJobsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['indeed-countries'],
        params: JobsIndeedCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIndeedCountriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['indeed-job'],
        params: JobsIndeedJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIndeedJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['indeed-locations-suggest'],
        params: JobsIndeedLocationsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIndeedLocationsSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['indeed-search'],
        params: JobsIndeedSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIndeedSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['iskur-districts'],
        params: JobsIskurDistrictsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIskurDistrictsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['iskur-filters'],
        params: JobsIskurFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIskurFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['iskur-job'],
        params: JobsIskurJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIskurJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['iskur-occupations'],
        params: JobsIskurOccupationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIskurOccupationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['iskur-search'],
        params: JobsIskurSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIskurSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobbank-job'],
        params: JobsJobbankJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobbank-job-titles-suggest'],
        params: JobsJobbankJobTitlesSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankJobTitlesSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobbank-job-how-to-apply'],
        params: JobsJobbankJobHowToApplyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankJobHowToApplyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobbank-locations-suggest'],
        params: JobsJobbankLocationsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankLocationsSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobbank-search'],
        params: JobsJobbankSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobbank-search-facets'],
        params: JobsJobbankSearchFacetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankSearchFacetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobroom-job'],
        params: JobsJobroomJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobroom-localities-suggest'],
        params: JobsJobroomLocalitiesSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomLocalitiesSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobroom-occupation-labels'],
        params: JobsJobroomOccupationLabelsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomOccupationLabelsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobroom-occupations-suggest'],
        params: JobsJobroomOccupationsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomOccupationsSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobroom-search'],
        params: JobsJobroomSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobroom-search-filters'],
        params: JobsJobroomSearchFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomSearchFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-ashby-board'],
        params: JobsAshbyBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAshbyBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-company-search'],
        params: JobsCompanySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsCompanySearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-eightfold-board'],
        params: JobsEightfoldBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEightfoldBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-eightfold-job'],
        params: JobsEightfoldJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEightfoldJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-gem-board'],
        params: JobsGemBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGemBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-greenhouse-board'],
        params: JobsGreenhouseBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGreenhouseBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-greenhouse-job'],
        params: JobsGreenhouseJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGreenhouseJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-gupy-board'],
        params: JobsGupyBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGupyBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-gupy-job'],
        params: JobsGupyJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGupyJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-hiring-signals'],
        params: JobsHiringSignalsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHiringSignalsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-icims-board'],
        params: JobsIcimsBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIcimsBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-icims-job'],
        params: JobsIcimsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIcimsJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-lever-posting'],
        params: JobsLeverPostingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsLeverPostingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-lever-postings'],
        params: JobsLeverPostingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsLeverPostingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-oracle-board'],
        params: JobsOracleBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsOracleBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-oracle-job'],
        params: JobsOracleJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsOracleJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-personio-feed'],
        params: JobsPersonioFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsPersonioFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-phenom-board'],
        params: JobsPhenomBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsPhenomBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-phenom-job'],
        params: JobsPhenomJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsPhenomJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-pinpoint-board'],
        params: JobsPinpointBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsPinpointBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-recruitee-offer'],
        params: JobsRecruiteeOfferParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsRecruiteeOfferResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-recruitee-offers'],
        params: JobsRecruiteeOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsRecruiteeOffersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-rippling-board'],
        params: JobsRipplingBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsRipplingBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-rippling-job'],
        params: JobsRipplingJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsRipplingJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-smartrecruiters-posting'],
        params: JobsSmartrecruitersPostingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsSmartrecruitersPostingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-smartrecruiters-postings'],
        params: JobsSmartrecruitersPostingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsSmartrecruitersPostingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-teamtailor-jobs'],
        params: JobsTeamtailorJobsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTeamtailorJobsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-ukg-board'],
        params: JobsUkgBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsUkgBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-workable-posting'],
        params: JobsWorkablePostingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkablePostingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-workable-postings'],
        params: JobsWorkablePostingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkablePostingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-workday-board'],
        params: JobsWorkdayBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkdayBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobs-workday-job'],
        params: JobsWorkdayJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkdayJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobtech-ad'],
        params: JobsJobtechAdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechAdResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobtech-complete'],
        params: JobsJobtechCompleteParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechCompleteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobtech-search'],
        params: JobsJobtechSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobtech-taxonomy-autocomplete'],
        params: JobsJobtechTaxonomyAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechTaxonomyAutocompleteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobtech-taxonomy-concepts'],
        params: JobsJobtechTaxonomyConceptsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechTaxonomyConceptsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobtech-taxonomy-types'],
        params: JobsJobtechTaxonomyTypesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechTaxonomyTypesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['jobtech-taxonomy-versions'],
        params: JobsJobtechTaxonomyVersionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechTaxonomyVersionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['karirhub-codes'],
        params: JobsKarirhubCodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsKarirhubCodesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['karirhub-search'],
        params: JobsKarirhubSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsKarirhubSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['karirhub-skills'],
        params: JobsKarirhubSkillsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsKarirhubSkillsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['karirhub-vacancy'],
        params: JobsKarirhubVacancyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsKarirhubVacancyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['meta-jobs-job'],
        params: JobsMetaJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMetaJobsJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['meta-jobs-list'],
        params: JobsMetaJobsListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMetaJobsListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['meta-jobs-search'],
        params: JobsMetaJobsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMetaJobsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mpsv-codelists'],
        params: JobsMpsvCodelistsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvCodelistsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mpsv-districts'],
        params: JobsMpsvDistrictsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvDistrictsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mpsv-job'],
        params: JobsMpsvJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mpsv-municipalities'],
        params: JobsMpsvMunicipalitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvMunicipalitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mpsv-regions'],
        params: JobsMpsvRegionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvRegionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mpsv-search'],
        params: JobsMpsvSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mycareersfuture-companies-search'],
        params: JobsMycareersfutureCompaniesSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureCompaniesSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mycareersfuture-company'],
        params: JobsMycareersfutureCompanyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureCompanyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mycareersfuture-company-jobs'],
        params: JobsMycareersfutureCompanyJobsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureCompanyJobsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mycareersfuture-job'],
        params: JobsMycareersfutureJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mycareersfuture-job-titles-suggest'],
        params: JobsMycareersfutureJobTitlesSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureJobTitlesSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mycareersfuture-search'],
        params: JobsMycareersfutureSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mycareersfuture-search-filters'],
        params: JobsMycareersfutureSearchFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureSearchFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mycareersfuture-skills-suggest'],
        params: JobsMycareersfutureSkillsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureSkillsSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mymsd-filters'],
        params: JobsMymsdFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMymsdFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mymsd-job'],
        params: JobsMymsdJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMymsdJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mymsd-locations'],
        params: JobsMymsdLocationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMymsdLocationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mymsd-search'],
        params: JobsMymsdSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMymsdSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ncs-filters'],
        params: JobsNcsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ncs-functional-areas'],
        params: JobsNcsFunctionalAreasParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsFunctionalAreasResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ncs-international'],
        params: JobsNcsInternationalParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsInternationalResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ncs-job'],
        params: JobsNcsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ncs-search'],
        params: JobsNcsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['ncs-suggest'],
        params: JobsNcsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['neaims-filters'],
        params: JobsNeaimsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNeaimsFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['neaims-job'],
        params: JobsNeaimsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNeaimsJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['neaims-search'],
        params: JobsNeaimsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNeaimsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['neaims-similar'],
        params: JobsNeaimsSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNeaimsSimilarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['taiwanjobs-codes'],
        params: JobsTaiwanjobsCodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTaiwanjobsCodesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['taiwanjobs-filters'],
        params: JobsTaiwanjobsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTaiwanjobsFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['taiwanjobs-job'],
        params: JobsTaiwanjobsJobParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTaiwanjobsJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['taiwanjobs-search'],
        params: JobsTaiwanjobsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTaiwanjobsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tesla-jobs-job'],
        params: JobsTeslaJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTeslaJobsJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tesla-jobs-list'],
        params: JobsTeslaJobsListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTeslaJobsListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tyomarkkinatori-codes'],
        params: JobsTyomarkkinatoriCodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTyomarkkinatoriCodesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tyomarkkinatori-job'],
        params: JobsTyomarkkinatoriJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTyomarkkinatoriJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tyomarkkinatori-occupations'],
        params: JobsTyomarkkinatoriOccupationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTyomarkkinatoriOccupationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['tyomarkkinatori-search'],
        params: JobsTyomarkkinatoriSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTyomarkkinatoriSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['usajobs-filters'],
        params: JobsUsajobsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsUsajobsFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['usajobs-job'],
        params: JobsUsajobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsUsajobsJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['usajobs-search'],
        params: JobsUsajobsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsUsajobsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['usajobs-suggest'],
        params: JobsUsajobsSuggestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsUsajobsSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['work24-codes'],
        params: JobsWork24CodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWork24CodesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['work24-filters'],
        params: JobsWork24FiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWork24FiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['work24-job'],
        params: JobsWork24JobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWork24JobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['work24-search'],
        params: JobsWork24SearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWork24SearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['workforceaustralia-filters'],
        params: JobsWorkforceaustraliaFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['workforceaustralia-in-demand'],
        params: JobsWorkforceaustraliaInDemandParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaInDemandResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['workforceaustralia-job'],
        params: JobsWorkforceaustraliaJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaJobResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['workforceaustralia-occupations'],
        params: JobsWorkforceaustraliaOccupationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaOccupationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['workforceaustralia-search'],
        params: JobsWorkforceaustraliaSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['workforceaustralia-suggest'],
        params: JobsWorkforceaustraliaSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-jobs-categories'],
        params: JobsAmazonJobsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAmazonJobsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-jobs-job'],
        params: JobsAmazonJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAmazonJobsJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['amazon-jobs-search'],
        params: JobsAmazonJobsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAmazonJobsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-jobs-job'],
        params: JobsAppleJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAppleJobsJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-jobs-locations'],
        params: JobsAppleJobsLocationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAppleJobsLocationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-jobs-search'],
        params: JobsAppleJobsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAppleJobsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeidsplassen-ad'],
        params: JobsArbeidsplassenAdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeidsplassenAdResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeidsplassen-filters'],
        params: JobsArbeidsplassenFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeidsplassenFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeidsplassen-locations'],
        params: JobsArbeidsplassenLocationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeidsplassenLocationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeidsplassen-search'],
        params: JobsArbeidsplassenSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeidsplassenSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeitsagentur-employer'],
        params: JobsArbeitsagenturEmployerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturEmployerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeitsagentur-filters'],
        params: JobsArbeitsagenturFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeitsagentur-internships'],
        params: JobsArbeitsagenturInternshipsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturInternshipsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeitsagentur-job'],
        params: JobsArbeitsagenturJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeitsagentur-jobs'],
        params: JobsArbeitsagenturJobsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturJobsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeitsagentur-occupations'],
        params: JobsArbeitsagenturOccupationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturOccupationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeitsagentur-places'],
        params: JobsArbeitsagenturPlacesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturPlacesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['arbeitsagentur-suggest'],
        params: JobsArbeitsagenturSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsArbeitsagenturSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['buscadordeempleo-filters'],
        params: JobsBuscadordeempleoFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsBuscadordeempleoFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['buscadordeempleo-search'],
        params: JobsBuscadordeempleoSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsBuscadordeempleoSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['buscadordeempleo-vacancy'],
        params: JobsBuscadordeempleoVacancyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsBuscadordeempleoVacancyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dpsa-circular'],
        params: JobsDpsaCircularParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsDpsaCircularResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dpsa-circulars'],
        params: JobsDpsaCircularsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsDpsaCircularsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dpsa-post'],
        params: JobsDpsaPostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsDpsaPostResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dpsa-posts'],
        params: JobsDpsaPostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsDpsaPostsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eures-filters'],
        params: JobsEuresFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eures-job'],
        params: JobsEuresJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eures-locations'],
        params: JobsEuresLocationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresLocationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eures-occupations'],
        params: JobsEuresOccupationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresOccupationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eures-search'],
        params: JobsEuresSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eures-skills'],
        params: JobsEuresSkillsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresSkillsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['eures-stats'],
        params: JobsEuresStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEuresStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['findajob-filters'],
        params: JobsFindajobFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsFindajobFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['findajob-job'],
        params: JobsFindajobJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsFindajobJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['findajob-locations'],
        params: JobsFindajobLocationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsFindajobLocationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['findajob-search'],
        params: JobsFindajobSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsFindajobSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['google-jobs-job'],
        params: JobsGoogleJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGoogleJobsJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['google-jobs-search'],
        params: JobsGoogleJobsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGoogleJobsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hellowork-codes'],
        params: JobsHelloworkCodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHelloworkCodesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hellowork-filters'],
        params: JobsHelloworkFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHelloworkFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hellowork-job'],
        params: JobsHelloworkJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHelloworkJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hellowork-search'],
        params: JobsHelloworkSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHelloworkSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hkies-filters'],
        params: JobsHkiesFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHkiesFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hkies-job'],
        params: JobsHkiesJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHkiesJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hkies-job-titles'],
        params: JobsHkiesJobTitlesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHkiesJobTitlesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hkies-search'],
        params: JobsHkiesSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHkiesSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ibm-jobs-filters'],
        params: JobsIbmJobsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIbmJobsFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ibm-jobs-job'],
        params: JobsIbmJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIbmJobsJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ibm-jobs-search'],
        params: JobsIbmJobsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIbmJobsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['indeed-countries'],
        params: JobsIndeedCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIndeedCountriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['indeed-job'],
        params: JobsIndeedJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIndeedJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['indeed-locations-suggest'],
        params: JobsIndeedLocationsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIndeedLocationsSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['indeed-search'],
        params: JobsIndeedSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIndeedSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['iskur-districts'],
        params: JobsIskurDistrictsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIskurDistrictsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['iskur-filters'],
        params: JobsIskurFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIskurFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['iskur-job'],
        params: JobsIskurJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIskurJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['iskur-occupations'],
        params: JobsIskurOccupationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIskurOccupationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['iskur-search'],
        params: JobsIskurSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIskurSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobbank-job'],
        params: JobsJobbankJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobbank-job-titles-suggest'],
        params: JobsJobbankJobTitlesSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankJobTitlesSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobbank-job-how-to-apply'],
        params: JobsJobbankJobHowToApplyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankJobHowToApplyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobbank-locations-suggest'],
        params: JobsJobbankLocationsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankLocationsSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobbank-search'],
        params: JobsJobbankSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobbank-search-facets'],
        params: JobsJobbankSearchFacetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobbankSearchFacetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobroom-job'],
        params: JobsJobroomJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobroom-localities-suggest'],
        params: JobsJobroomLocalitiesSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomLocalitiesSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobroom-occupation-labels'],
        params: JobsJobroomOccupationLabelsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomOccupationLabelsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobroom-occupations-suggest'],
        params: JobsJobroomOccupationsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomOccupationsSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobroom-search'],
        params: JobsJobroomSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobroom-search-filters'],
        params: JobsJobroomSearchFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobroomSearchFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-ashby-board'],
        params: JobsAshbyBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsAshbyBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-company-search'],
        params: JobsCompanySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsCompanySearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-eightfold-board'],
        params: JobsEightfoldBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEightfoldBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-eightfold-job'],
        params: JobsEightfoldJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsEightfoldJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-gem-board'],
        params: JobsGemBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGemBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-greenhouse-board'],
        params: JobsGreenhouseBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGreenhouseBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-greenhouse-job'],
        params: JobsGreenhouseJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGreenhouseJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-gupy-board'],
        params: JobsGupyBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGupyBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-gupy-job'],
        params: JobsGupyJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsGupyJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-hiring-signals'],
        params: JobsHiringSignalsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsHiringSignalsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-icims-board'],
        params: JobsIcimsBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIcimsBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-icims-job'],
        params: JobsIcimsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsIcimsJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-lever-posting'],
        params: JobsLeverPostingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsLeverPostingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-lever-postings'],
        params: JobsLeverPostingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsLeverPostingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-oracle-board'],
        params: JobsOracleBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsOracleBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-oracle-job'],
        params: JobsOracleJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsOracleJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-personio-feed'],
        params: JobsPersonioFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsPersonioFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-phenom-board'],
        params: JobsPhenomBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsPhenomBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-phenom-job'],
        params: JobsPhenomJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsPhenomJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-pinpoint-board'],
        params: JobsPinpointBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsPinpointBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-recruitee-offer'],
        params: JobsRecruiteeOfferParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsRecruiteeOfferResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-recruitee-offers'],
        params: JobsRecruiteeOffersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsRecruiteeOffersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-rippling-board'],
        params: JobsRipplingBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsRipplingBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-rippling-job'],
        params: JobsRipplingJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsRipplingJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-smartrecruiters-posting'],
        params: JobsSmartrecruitersPostingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsSmartrecruitersPostingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-smartrecruiters-postings'],
        params: JobsSmartrecruitersPostingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsSmartrecruitersPostingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-teamtailor-jobs'],
        params: JobsTeamtailorJobsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTeamtailorJobsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-ukg-board'],
        params: JobsUkgBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsUkgBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-workable-posting'],
        params: JobsWorkablePostingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkablePostingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-workable-postings'],
        params: JobsWorkablePostingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkablePostingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-workday-board'],
        params: JobsWorkdayBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkdayBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobs-workday-job'],
        params: JobsWorkdayJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkdayJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobtech-ad'],
        params: JobsJobtechAdParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechAdResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobtech-complete'],
        params: JobsJobtechCompleteParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechCompleteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobtech-search'],
        params: JobsJobtechSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobtech-taxonomy-autocomplete'],
        params: JobsJobtechTaxonomyAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechTaxonomyAutocompleteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobtech-taxonomy-concepts'],
        params: JobsJobtechTaxonomyConceptsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechTaxonomyConceptsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobtech-taxonomy-types'],
        params: JobsJobtechTaxonomyTypesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechTaxonomyTypesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['jobtech-taxonomy-versions'],
        params: JobsJobtechTaxonomyVersionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsJobtechTaxonomyVersionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['karirhub-codes'],
        params: JobsKarirhubCodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsKarirhubCodesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['karirhub-search'],
        params: JobsKarirhubSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsKarirhubSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['karirhub-skills'],
        params: JobsKarirhubSkillsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsKarirhubSkillsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['karirhub-vacancy'],
        params: JobsKarirhubVacancyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsKarirhubVacancyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['meta-jobs-job'],
        params: JobsMetaJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMetaJobsJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['meta-jobs-list'],
        params: JobsMetaJobsListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMetaJobsListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['meta-jobs-search'],
        params: JobsMetaJobsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMetaJobsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mpsv-codelists'],
        params: JobsMpsvCodelistsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvCodelistsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mpsv-districts'],
        params: JobsMpsvDistrictsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvDistrictsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mpsv-job'],
        params: JobsMpsvJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mpsv-municipalities'],
        params: JobsMpsvMunicipalitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvMunicipalitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mpsv-regions'],
        params: JobsMpsvRegionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvRegionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mpsv-search'],
        params: JobsMpsvSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMpsvSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mycareersfuture-companies-search'],
        params: JobsMycareersfutureCompaniesSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureCompaniesSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mycareersfuture-company'],
        params: JobsMycareersfutureCompanyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureCompanyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mycareersfuture-company-jobs'],
        params: JobsMycareersfutureCompanyJobsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureCompanyJobsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mycareersfuture-job'],
        params: JobsMycareersfutureJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mycareersfuture-job-titles-suggest'],
        params: JobsMycareersfutureJobTitlesSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureJobTitlesSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mycareersfuture-search'],
        params: JobsMycareersfutureSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mycareersfuture-search-filters'],
        params: JobsMycareersfutureSearchFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureSearchFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mycareersfuture-skills-suggest'],
        params: JobsMycareersfutureSkillsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMycareersfutureSkillsSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mymsd-filters'],
        params: JobsMymsdFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMymsdFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mymsd-job'],
        params: JobsMymsdJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMymsdJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mymsd-locations'],
        params: JobsMymsdLocationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMymsdLocationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mymsd-search'],
        params: JobsMymsdSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsMymsdSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ncs-filters'],
        params: JobsNcsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ncs-functional-areas'],
        params: JobsNcsFunctionalAreasParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsFunctionalAreasResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ncs-international'],
        params: JobsNcsInternationalParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsInternationalResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ncs-job'],
        params: JobsNcsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ncs-search'],
        params: JobsNcsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['ncs-suggest'],
        params: JobsNcsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNcsSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['neaims-filters'],
        params: JobsNeaimsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNeaimsFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['neaims-job'],
        params: JobsNeaimsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNeaimsJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['neaims-search'],
        params: JobsNeaimsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNeaimsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['neaims-similar'],
        params: JobsNeaimsSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsNeaimsSimilarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['taiwanjobs-codes'],
        params: JobsTaiwanjobsCodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTaiwanjobsCodesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['taiwanjobs-filters'],
        params: JobsTaiwanjobsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTaiwanjobsFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['taiwanjobs-job'],
        params: JobsTaiwanjobsJobParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTaiwanjobsJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['taiwanjobs-search'],
        params: JobsTaiwanjobsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTaiwanjobsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tesla-jobs-job'],
        params: JobsTeslaJobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTeslaJobsJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tesla-jobs-list'],
        params: JobsTeslaJobsListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTeslaJobsListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tyomarkkinatori-codes'],
        params: JobsTyomarkkinatoriCodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTyomarkkinatoriCodesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tyomarkkinatori-job'],
        params: JobsTyomarkkinatoriJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTyomarkkinatoriJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tyomarkkinatori-occupations'],
        params: JobsTyomarkkinatoriOccupationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTyomarkkinatoriOccupationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['tyomarkkinatori-search'],
        params: JobsTyomarkkinatoriSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsTyomarkkinatoriSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['usajobs-filters'],
        params: JobsUsajobsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsUsajobsFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['usajobs-job'],
        params: JobsUsajobsJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsUsajobsJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['usajobs-search'],
        params: JobsUsajobsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsUsajobsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['usajobs-suggest'],
        params: JobsUsajobsSuggestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsUsajobsSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['work24-codes'],
        params: JobsWork24CodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWork24CodesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['work24-filters'],
        params: JobsWork24FiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWork24FiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['work24-job'],
        params: JobsWork24JobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWork24JobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['work24-search'],
        params: JobsWork24SearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWork24SearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['workforceaustralia-filters'],
        params: JobsWorkforceaustraliaFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['workforceaustralia-in-demand'],
        params: JobsWorkforceaustraliaInDemandParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaInDemandResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['workforceaustralia-job'],
        params: JobsWorkforceaustraliaJobParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaJobResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['workforceaustralia-occupations'],
        params: JobsWorkforceaustraliaOccupationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaOccupationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['workforceaustralia-search'],
        params: JobsWorkforceaustraliaSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['workforceaustralia-suggest'],
        params: JobsWorkforceaustraliaSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> JobsWorkforceaustraliaSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class JobsClient(CrawloraClient):
    def __enter__(self) -> JobsClient: ...
    @overload
    def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesTextResponseParams]) -> str: ...
    @overload
    def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesDefaultParams]) -> JobsAmazonJobsCategoriesResponse: ...
    @overload
    def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobTextResponseParams]) -> str: ...
    @overload
    def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobDefaultParams]) -> JobsAmazonJobsJobResponse: ...
    @overload
    def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchTextResponseParams]) -> str: ...
    @overload
    def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchDefaultParams]) -> JobsAmazonJobsSearchResponse: ...
    @overload
    def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobTextResponseParams]) -> str: ...
    @overload
    def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobDefaultParams]) -> JobsAppleJobsJobResponse: ...
    @overload
    def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsTextResponseParams]) -> str: ...
    @overload
    def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsDefaultParams]) -> JobsAppleJobsLocationsResponse: ...
    @overload
    def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchTextResponseParams]) -> str: ...
    @overload
    def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchDefaultParams]) -> JobsAppleJobsSearchResponse: ...
    @overload
    def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdStreamParams]) -> BinaryIO: ...
    @overload
    def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdTextResponseParams]) -> str: ...
    @overload
    def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdDefaultParams]) -> JobsArbeidsplassenAdResponse: ...
    @overload
    def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersTextResponseParams]) -> str: ...
    @overload
    def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersDefaultParams]) -> JobsArbeidsplassenFiltersResponse: ...
    @overload
    def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsTextResponseParams]) -> str: ...
    @overload
    def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsDefaultParams]) -> JobsArbeidsplassenLocationsResponse: ...
    @overload
    def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchStreamParams]) -> BinaryIO: ...
    @overload
    def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchTextResponseParams]) -> str: ...
    @overload
    def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchDefaultParams]) -> JobsArbeidsplassenSearchResponse: ...
    @overload
    def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerDefaultParams]) -> JobsArbeitsagenturEmployerResponse: ...
    @overload
    def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersDefaultParams]) -> JobsArbeitsagenturFiltersResponse: ...
    @overload
    def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsDefaultParams]) -> JobsArbeitsagenturInternshipsResponse: ...
    @overload
    def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobDefaultParams]) -> JobsArbeitsagenturJobResponse: ...
    @overload
    def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsDefaultParams]) -> JobsArbeitsagenturJobsResponse: ...
    @overload
    def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsDefaultParams]) -> JobsArbeitsagenturOccupationsResponse: ...
    @overload
    def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesDefaultParams]) -> JobsArbeitsagenturPlacesResponse: ...
    @overload
    def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestTextResponseParams]) -> str: ...
    @overload
    def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestDefaultParams]) -> JobsArbeitsagenturSuggestResponse: ...
    @overload
    def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersTextResponseParams]) -> str: ...
    @overload
    def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersDefaultParams]) -> JobsBuscadordeempleoFiltersResponse: ...
    @overload
    def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchStreamParams]) -> BinaryIO: ...
    @overload
    def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchTextResponseParams]) -> str: ...
    @overload
    def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchDefaultParams]) -> JobsBuscadordeempleoSearchResponse: ...
    @overload
    def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyStreamParams]) -> BinaryIO: ...
    @overload
    def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyTextResponseParams]) -> str: ...
    @overload
    def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyDefaultParams]) -> JobsBuscadordeempleoVacancyResponse: ...
    @overload
    def dpsa_circular(self, **params: Unpack[JobsDpsaCircularStreamParams]) -> BinaryIO: ...
    @overload
    def dpsa_circular(self, **params: Unpack[JobsDpsaCircularTextResponseParams]) -> str: ...
    @overload
    def dpsa_circular(self, **params: Unpack[JobsDpsaCircularDefaultParams]) -> JobsDpsaCircularResponse: ...
    @overload
    def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsStreamParams]) -> BinaryIO: ...
    @overload
    def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsTextResponseParams]) -> str: ...
    @overload
    def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsDefaultParams]) -> JobsDpsaCircularsResponse: ...
    @overload
    def dpsa_post(self, **params: Unpack[JobsDpsaPostStreamParams]) -> BinaryIO: ...
    @overload
    def dpsa_post(self, **params: Unpack[JobsDpsaPostTextResponseParams]) -> str: ...
    @overload
    def dpsa_post(self, **params: Unpack[JobsDpsaPostDefaultParams]) -> JobsDpsaPostResponse: ...
    @overload
    def dpsa_posts(self, **params: Unpack[JobsDpsaPostsStreamParams]) -> BinaryIO: ...
    @overload
    def dpsa_posts(self, **params: Unpack[JobsDpsaPostsTextResponseParams]) -> str: ...
    @overload
    def dpsa_posts(self, **params: Unpack[JobsDpsaPostsDefaultParams]) -> JobsDpsaPostsResponse: ...
    @overload
    def eures_filters(self, **params: Unpack[JobsEuresFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def eures_filters(self, **params: Unpack[JobsEuresFiltersTextResponseParams]) -> str: ...
    @overload
    def eures_filters(self, **params: Unpack[JobsEuresFiltersDefaultParams]) -> JobsEuresFiltersResponse: ...
    @overload
    def eures_job(self, **params: Unpack[JobsEuresJobStreamParams]) -> BinaryIO: ...
    @overload
    def eures_job(self, **params: Unpack[JobsEuresJobTextResponseParams]) -> str: ...
    @overload
    def eures_job(self, **params: Unpack[JobsEuresJobDefaultParams]) -> JobsEuresJobResponse: ...
    @overload
    def eures_locations(self, **params: Unpack[JobsEuresLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def eures_locations(self, **params: Unpack[JobsEuresLocationsTextResponseParams]) -> str: ...
    @overload
    def eures_locations(self, **params: Unpack[JobsEuresLocationsDefaultParams]) -> JobsEuresLocationsResponse: ...
    @overload
    def eures_occupations(self, **params: Unpack[JobsEuresOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    def eures_occupations(self, **params: Unpack[JobsEuresOccupationsTextResponseParams]) -> str: ...
    @overload
    def eures_occupations(self, **params: Unpack[JobsEuresOccupationsDefaultParams]) -> JobsEuresOccupationsResponse: ...
    @overload
    def eures_search(self, **params: Unpack[JobsEuresSearchStreamParams]) -> BinaryIO: ...
    @overload
    def eures_search(self, **params: Unpack[JobsEuresSearchTextResponseParams]) -> str: ...
    @overload
    def eures_search(self, **params: Unpack[JobsEuresSearchDefaultParams]) -> JobsEuresSearchResponse: ...
    @overload
    def eures_skills(self, **params: Unpack[JobsEuresSkillsStreamParams]) -> BinaryIO: ...
    @overload
    def eures_skills(self, **params: Unpack[JobsEuresSkillsTextResponseParams]) -> str: ...
    @overload
    def eures_skills(self, **params: Unpack[JobsEuresSkillsDefaultParams]) -> JobsEuresSkillsResponse: ...
    @overload
    def eures_stats(self, **params: Unpack[JobsEuresStatsStreamParams]) -> BinaryIO: ...
    @overload
    def eures_stats(self, **params: Unpack[JobsEuresStatsTextResponseParams]) -> str: ...
    @overload
    def eures_stats(self, **params: Unpack[JobsEuresStatsDefaultParams]) -> JobsEuresStatsResponse: ...
    @overload
    def findajob_filters(self, **params: Unpack[JobsFindajobFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def findajob_filters(self, **params: Unpack[JobsFindajobFiltersTextResponseParams]) -> str: ...
    @overload
    def findajob_filters(self, **params: Unpack[JobsFindajobFiltersDefaultParams]) -> JobsFindajobFiltersResponse: ...
    @overload
    def findajob_job(self, **params: Unpack[JobsFindajobJobStreamParams]) -> BinaryIO: ...
    @overload
    def findajob_job(self, **params: Unpack[JobsFindajobJobTextResponseParams]) -> str: ...
    @overload
    def findajob_job(self, **params: Unpack[JobsFindajobJobDefaultParams]) -> JobsFindajobJobResponse: ...
    @overload
    def findajob_locations(self, **params: Unpack[JobsFindajobLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def findajob_locations(self, **params: Unpack[JobsFindajobLocationsTextResponseParams]) -> str: ...
    @overload
    def findajob_locations(self, **params: Unpack[JobsFindajobLocationsDefaultParams]) -> JobsFindajobLocationsResponse: ...
    @overload
    def findajob_search(self, **params: Unpack[JobsFindajobSearchStreamParams]) -> BinaryIO: ...
    @overload
    def findajob_search(self, **params: Unpack[JobsFindajobSearchTextResponseParams]) -> str: ...
    @overload
    def findajob_search(self, **params: Unpack[JobsFindajobSearchDefaultParams]) -> JobsFindajobSearchResponse: ...
    @overload
    def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobTextResponseParams]) -> str: ...
    @overload
    def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobDefaultParams]) -> JobsGoogleJobsJobResponse: ...
    @overload
    def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchTextResponseParams]) -> str: ...
    @overload
    def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchDefaultParams]) -> JobsGoogleJobsSearchResponse: ...
    @overload
    def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesStreamParams]) -> BinaryIO: ...
    @overload
    def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesTextResponseParams]) -> str: ...
    @overload
    def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesDefaultParams]) -> JobsHelloworkCodesResponse: ...
    @overload
    def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersTextResponseParams]) -> str: ...
    @overload
    def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersDefaultParams]) -> JobsHelloworkFiltersResponse: ...
    @overload
    def hellowork_job(self, **params: Unpack[JobsHelloworkJobStreamParams]) -> BinaryIO: ...
    @overload
    def hellowork_job(self, **params: Unpack[JobsHelloworkJobTextResponseParams]) -> str: ...
    @overload
    def hellowork_job(self, **params: Unpack[JobsHelloworkJobDefaultParams]) -> JobsHelloworkJobResponse: ...
    @overload
    def hellowork_search(self, **params: Unpack[JobsHelloworkSearchStreamParams]) -> BinaryIO: ...
    @overload
    def hellowork_search(self, **params: Unpack[JobsHelloworkSearchTextResponseParams]) -> str: ...
    @overload
    def hellowork_search(self, **params: Unpack[JobsHelloworkSearchDefaultParams]) -> JobsHelloworkSearchResponse: ...
    @overload
    def hkies_filters(self, **params: Unpack[JobsHkiesFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def hkies_filters(self, **params: Unpack[JobsHkiesFiltersTextResponseParams]) -> str: ...
    @overload
    def hkies_filters(self, **params: Unpack[JobsHkiesFiltersDefaultParams]) -> JobsHkiesFiltersResponse: ...
    @overload
    def hkies_job(self, **params: Unpack[JobsHkiesJobStreamParams]) -> BinaryIO: ...
    @overload
    def hkies_job(self, **params: Unpack[JobsHkiesJobTextResponseParams]) -> str: ...
    @overload
    def hkies_job(self, **params: Unpack[JobsHkiesJobDefaultParams]) -> JobsHkiesJobResponse: ...
    @overload
    def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesStreamParams]) -> BinaryIO: ...
    @overload
    def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesTextResponseParams]) -> str: ...
    @overload
    def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesDefaultParams]) -> JobsHkiesJobTitlesResponse: ...
    @overload
    def hkies_search(self, **params: Unpack[JobsHkiesSearchStreamParams]) -> BinaryIO: ...
    @overload
    def hkies_search(self, **params: Unpack[JobsHkiesSearchTextResponseParams]) -> str: ...
    @overload
    def hkies_search(self, **params: Unpack[JobsHkiesSearchDefaultParams]) -> JobsHkiesSearchResponse: ...
    @overload
    def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersTextResponseParams]) -> str: ...
    @overload
    def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersDefaultParams]) -> JobsIbmJobsFiltersResponse: ...
    @overload
    def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobTextResponseParams]) -> str: ...
    @overload
    def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobDefaultParams]) -> JobsIbmJobsJobResponse: ...
    @overload
    def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchTextResponseParams]) -> str: ...
    @overload
    def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchDefaultParams]) -> JobsIbmJobsSearchResponse: ...
    @overload
    def indeed_countries(self, **params: Unpack[JobsIndeedCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def indeed_countries(self, **params: Unpack[JobsIndeedCountriesTextResponseParams]) -> str: ...
    @overload
    def indeed_countries(self, **params: Unpack[JobsIndeedCountriesDefaultParams]) -> JobsIndeedCountriesResponse: ...
    @overload
    def indeed_job(self, **params: Unpack[JobsIndeedJobStreamParams]) -> BinaryIO: ...
    @overload
    def indeed_job(self, **params: Unpack[JobsIndeedJobTextResponseParams]) -> str: ...
    @overload
    def indeed_job(self, **params: Unpack[JobsIndeedJobDefaultParams]) -> JobsIndeedJobResponse: ...
    @overload
    def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestTextResponseParams]) -> str: ...
    @overload
    def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestDefaultParams]) -> JobsIndeedLocationsSuggestResponse: ...
    @overload
    def indeed_search(self, **params: Unpack[JobsIndeedSearchStreamParams]) -> BinaryIO: ...
    @overload
    def indeed_search(self, **params: Unpack[JobsIndeedSearchTextResponseParams]) -> str: ...
    @overload
    def indeed_search(self, **params: Unpack[JobsIndeedSearchDefaultParams]) -> JobsIndeedSearchResponse: ...
    @overload
    def iskur_districts(self, **params: Unpack[JobsIskurDistrictsStreamParams]) -> BinaryIO: ...
    @overload
    def iskur_districts(self, **params: Unpack[JobsIskurDistrictsTextResponseParams]) -> str: ...
    @overload
    def iskur_districts(self, **params: Unpack[JobsIskurDistrictsDefaultParams]) -> JobsIskurDistrictsResponse: ...
    @overload
    def iskur_filters(self, **params: Unpack[JobsIskurFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def iskur_filters(self, **params: Unpack[JobsIskurFiltersTextResponseParams]) -> str: ...
    @overload
    def iskur_filters(self, **params: Unpack[JobsIskurFiltersDefaultParams]) -> JobsIskurFiltersResponse: ...
    @overload
    def iskur_job(self, **params: Unpack[JobsIskurJobStreamParams]) -> BinaryIO: ...
    @overload
    def iskur_job(self, **params: Unpack[JobsIskurJobTextResponseParams]) -> str: ...
    @overload
    def iskur_job(self, **params: Unpack[JobsIskurJobDefaultParams]) -> JobsIskurJobResponse: ...
    @overload
    def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsTextResponseParams]) -> str: ...
    @overload
    def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsDefaultParams]) -> JobsIskurOccupationsResponse: ...
    @overload
    def iskur_search(self, **params: Unpack[JobsIskurSearchStreamParams]) -> BinaryIO: ...
    @overload
    def iskur_search(self, **params: Unpack[JobsIskurSearchTextResponseParams]) -> str: ...
    @overload
    def iskur_search(self, **params: Unpack[JobsIskurSearchDefaultParams]) -> JobsIskurSearchResponse: ...
    @overload
    def jobbank_job(self, **params: Unpack[JobsJobbankJobStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_job(self, **params: Unpack[JobsJobbankJobTextResponseParams]) -> str: ...
    @overload
    def jobbank_job(self, **params: Unpack[JobsJobbankJobDefaultParams]) -> JobsJobbankJobResponse: ...
    @overload
    def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestTextResponseParams]) -> str: ...
    @overload
    def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestDefaultParams]) -> JobsJobbankJobTitlesSuggestResponse: ...
    @overload
    def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyTextResponseParams]) -> str: ...
    @overload
    def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyDefaultParams]) -> JobsJobbankJobHowToApplyResponse: ...
    @overload
    def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestTextResponseParams]) -> str: ...
    @overload
    def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestDefaultParams]) -> JobsJobbankLocationsSuggestResponse: ...
    @overload
    def jobbank_search(self, **params: Unpack[JobsJobbankSearchStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_search(self, **params: Unpack[JobsJobbankSearchTextResponseParams]) -> str: ...
    @overload
    def jobbank_search(self, **params: Unpack[JobsJobbankSearchDefaultParams]) -> JobsJobbankSearchResponse: ...
    @overload
    def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsStreamParams]) -> BinaryIO: ...
    @overload
    def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsTextResponseParams]) -> str: ...
    @overload
    def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsDefaultParams]) -> JobsJobbankSearchFacetsResponse: ...
    @overload
    def jobroom_job(self, **params: Unpack[JobsJobroomJobStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_job(self, **params: Unpack[JobsJobroomJobTextResponseParams]) -> str: ...
    @overload
    def jobroom_job(self, **params: Unpack[JobsJobroomJobDefaultParams]) -> JobsJobroomJobResponse: ...
    @overload
    def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestTextResponseParams]) -> str: ...
    @overload
    def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestDefaultParams]) -> JobsJobroomLocalitiesSuggestResponse: ...
    @overload
    def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsTextResponseParams]) -> str: ...
    @overload
    def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsDefaultParams]) -> JobsJobroomOccupationLabelsResponse: ...
    @overload
    def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestTextResponseParams]) -> str: ...
    @overload
    def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestDefaultParams]) -> JobsJobroomOccupationsSuggestResponse: ...
    @overload
    def jobroom_search(self, **params: Unpack[JobsJobroomSearchStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_search(self, **params: Unpack[JobsJobroomSearchTextResponseParams]) -> str: ...
    @overload
    def jobroom_search(self, **params: Unpack[JobsJobroomSearchDefaultParams]) -> JobsJobroomSearchResponse: ...
    @overload
    def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersTextResponseParams]) -> str: ...
    @overload
    def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersDefaultParams]) -> JobsJobroomSearchFiltersResponse: ...
    @overload
    def ashby_board(self, **params: Unpack[JobsAshbyBoardStreamParams]) -> BinaryIO: ...
    @overload
    def ashby_board(self, **params: Unpack[JobsAshbyBoardTextResponseParams]) -> str: ...
    @overload
    def ashby_board(self, **params: Unpack[JobsAshbyBoardDefaultParams]) -> JobsAshbyBoardResponse: ...
    @overload
    def company_search(self, **params: Unpack[JobsCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    def company_search(self, **params: Unpack[JobsCompanySearchTextResponseParams]) -> str: ...
    @overload
    def company_search(self, **params: Unpack[JobsCompanySearchDefaultParams]) -> JobsCompanySearchResponse: ...
    @overload
    def eightfold_board(self, **params: Unpack[JobsEightfoldBoardStreamParams]) -> BinaryIO: ...
    @overload
    def eightfold_board(self, **params: Unpack[JobsEightfoldBoardTextResponseParams]) -> str: ...
    @overload
    def eightfold_board(self, **params: Unpack[JobsEightfoldBoardDefaultParams]) -> JobsEightfoldBoardResponse: ...
    @overload
    def eightfold_job(self, **params: Unpack[JobsEightfoldJobStreamParams]) -> BinaryIO: ...
    @overload
    def eightfold_job(self, **params: Unpack[JobsEightfoldJobTextResponseParams]) -> str: ...
    @overload
    def eightfold_job(self, **params: Unpack[JobsEightfoldJobDefaultParams]) -> JobsEightfoldJobResponse: ...
    @overload
    def gem_board(self, **params: Unpack[JobsGemBoardStreamParams]) -> BinaryIO: ...
    @overload
    def gem_board(self, **params: Unpack[JobsGemBoardTextResponseParams]) -> str: ...
    @overload
    def gem_board(self, **params: Unpack[JobsGemBoardDefaultParams]) -> JobsGemBoardResponse: ...
    @overload
    def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardStreamParams]) -> BinaryIO: ...
    @overload
    def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardTextResponseParams]) -> str: ...
    @overload
    def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardDefaultParams]) -> JobsGreenhouseBoardResponse: ...
    @overload
    def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobStreamParams]) -> BinaryIO: ...
    @overload
    def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobTextResponseParams]) -> str: ...
    @overload
    def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobDefaultParams]) -> JobsGreenhouseJobResponse: ...
    @overload
    def gupy_board(self, **params: Unpack[JobsGupyBoardStreamParams]) -> BinaryIO: ...
    @overload
    def gupy_board(self, **params: Unpack[JobsGupyBoardTextResponseParams]) -> str: ...
    @overload
    def gupy_board(self, **params: Unpack[JobsGupyBoardDefaultParams]) -> JobsGupyBoardResponse: ...
    @overload
    def gupy_job(self, **params: Unpack[JobsGupyJobStreamParams]) -> BinaryIO: ...
    @overload
    def gupy_job(self, **params: Unpack[JobsGupyJobTextResponseParams]) -> str: ...
    @overload
    def gupy_job(self, **params: Unpack[JobsGupyJobDefaultParams]) -> JobsGupyJobResponse: ...
    @overload
    def hiring_signals(self, **params: Unpack[JobsHiringSignalsStreamParams]) -> BinaryIO: ...
    @overload
    def hiring_signals(self, **params: Unpack[JobsHiringSignalsTextResponseParams]) -> str: ...
    @overload
    def hiring_signals(self, **params: Unpack[JobsHiringSignalsDefaultParams]) -> JobsHiringSignalsResponse: ...
    @overload
    def icims_board(self, **params: Unpack[JobsIcimsBoardStreamParams]) -> BinaryIO: ...
    @overload
    def icims_board(self, **params: Unpack[JobsIcimsBoardTextResponseParams]) -> str: ...
    @overload
    def icims_board(self, **params: Unpack[JobsIcimsBoardDefaultParams]) -> JobsIcimsBoardResponse: ...
    @overload
    def icims_job(self, **params: Unpack[JobsIcimsJobStreamParams]) -> BinaryIO: ...
    @overload
    def icims_job(self, **params: Unpack[JobsIcimsJobTextResponseParams]) -> str: ...
    @overload
    def icims_job(self, **params: Unpack[JobsIcimsJobDefaultParams]) -> JobsIcimsJobResponse: ...
    @overload
    def lever_posting(self, **params: Unpack[JobsLeverPostingStreamParams]) -> BinaryIO: ...
    @overload
    def lever_posting(self, **params: Unpack[JobsLeverPostingTextResponseParams]) -> str: ...
    @overload
    def lever_posting(self, **params: Unpack[JobsLeverPostingDefaultParams]) -> JobsLeverPostingResponse: ...
    @overload
    def lever_postings(self, **params: Unpack[JobsLeverPostingsStreamParams]) -> BinaryIO: ...
    @overload
    def lever_postings(self, **params: Unpack[JobsLeverPostingsTextResponseParams]) -> str: ...
    @overload
    def lever_postings(self, **params: Unpack[JobsLeverPostingsDefaultParams]) -> JobsLeverPostingsResponse: ...
    @overload
    def oracle_board(self, **params: Unpack[JobsOracleBoardStreamParams]) -> BinaryIO: ...
    @overload
    def oracle_board(self, **params: Unpack[JobsOracleBoardTextResponseParams]) -> str: ...
    @overload
    def oracle_board(self, **params: Unpack[JobsOracleBoardDefaultParams]) -> JobsOracleBoardResponse: ...
    @overload
    def oracle_job(self, **params: Unpack[JobsOracleJobStreamParams]) -> BinaryIO: ...
    @overload
    def oracle_job(self, **params: Unpack[JobsOracleJobTextResponseParams]) -> str: ...
    @overload
    def oracle_job(self, **params: Unpack[JobsOracleJobDefaultParams]) -> JobsOracleJobResponse: ...
    @overload
    def personio_feed(self, **params: Unpack[JobsPersonioFeedStreamParams]) -> BinaryIO: ...
    @overload
    def personio_feed(self, **params: Unpack[JobsPersonioFeedTextResponseParams]) -> str: ...
    @overload
    def personio_feed(self, **params: Unpack[JobsPersonioFeedDefaultParams]) -> JobsPersonioFeedResponse: ...
    @overload
    def phenom_board(self, **params: Unpack[JobsPhenomBoardStreamParams]) -> BinaryIO: ...
    @overload
    def phenom_board(self, **params: Unpack[JobsPhenomBoardTextResponseParams]) -> str: ...
    @overload
    def phenom_board(self, **params: Unpack[JobsPhenomBoardDefaultParams]) -> JobsPhenomBoardResponse: ...
    @overload
    def phenom_job(self, **params: Unpack[JobsPhenomJobStreamParams]) -> BinaryIO: ...
    @overload
    def phenom_job(self, **params: Unpack[JobsPhenomJobTextResponseParams]) -> str: ...
    @overload
    def phenom_job(self, **params: Unpack[JobsPhenomJobDefaultParams]) -> JobsPhenomJobResponse: ...
    @overload
    def pinpoint_board(self, **params: Unpack[JobsPinpointBoardStreamParams]) -> BinaryIO: ...
    @overload
    def pinpoint_board(self, **params: Unpack[JobsPinpointBoardTextResponseParams]) -> str: ...
    @overload
    def pinpoint_board(self, **params: Unpack[JobsPinpointBoardDefaultParams]) -> JobsPinpointBoardResponse: ...
    @overload
    def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferStreamParams]) -> BinaryIO: ...
    @overload
    def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferTextResponseParams]) -> str: ...
    @overload
    def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferDefaultParams]) -> JobsRecruiteeOfferResponse: ...
    @overload
    def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersStreamParams]) -> BinaryIO: ...
    @overload
    def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersTextResponseParams]) -> str: ...
    @overload
    def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersDefaultParams]) -> JobsRecruiteeOffersResponse: ...
    @overload
    def rippling_board(self, **params: Unpack[JobsRipplingBoardStreamParams]) -> BinaryIO: ...
    @overload
    def rippling_board(self, **params: Unpack[JobsRipplingBoardTextResponseParams]) -> str: ...
    @overload
    def rippling_board(self, **params: Unpack[JobsRipplingBoardDefaultParams]) -> JobsRipplingBoardResponse: ...
    @overload
    def rippling_job(self, **params: Unpack[JobsRipplingJobStreamParams]) -> BinaryIO: ...
    @overload
    def rippling_job(self, **params: Unpack[JobsRipplingJobTextResponseParams]) -> str: ...
    @overload
    def rippling_job(self, **params: Unpack[JobsRipplingJobDefaultParams]) -> JobsRipplingJobResponse: ...
    @overload
    def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingStreamParams]) -> BinaryIO: ...
    @overload
    def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingTextResponseParams]) -> str: ...
    @overload
    def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingDefaultParams]) -> JobsSmartrecruitersPostingResponse: ...
    @overload
    def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsStreamParams]) -> BinaryIO: ...
    @overload
    def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsTextResponseParams]) -> str: ...
    @overload
    def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsDefaultParams]) -> JobsSmartrecruitersPostingsResponse: ...
    @overload
    def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsStreamParams]) -> BinaryIO: ...
    @overload
    def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsTextResponseParams]) -> str: ...
    @overload
    def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsDefaultParams]) -> JobsTeamtailorJobsResponse: ...
    @overload
    def ukg_board(self, **params: Unpack[JobsUkgBoardStreamParams]) -> BinaryIO: ...
    @overload
    def ukg_board(self, **params: Unpack[JobsUkgBoardTextResponseParams]) -> str: ...
    @overload
    def ukg_board(self, **params: Unpack[JobsUkgBoardDefaultParams]) -> JobsUkgBoardResponse: ...
    @overload
    def workable_posting(self, **params: Unpack[JobsWorkablePostingStreamParams]) -> BinaryIO: ...
    @overload
    def workable_posting(self, **params: Unpack[JobsWorkablePostingTextResponseParams]) -> str: ...
    @overload
    def workable_posting(self, **params: Unpack[JobsWorkablePostingDefaultParams]) -> JobsWorkablePostingResponse: ...
    @overload
    def workable_postings(self, **params: Unpack[JobsWorkablePostingsStreamParams]) -> BinaryIO: ...
    @overload
    def workable_postings(self, **params: Unpack[JobsWorkablePostingsTextResponseParams]) -> str: ...
    @overload
    def workable_postings(self, **params: Unpack[JobsWorkablePostingsDefaultParams]) -> JobsWorkablePostingsResponse: ...
    @overload
    def workday_board(self, **params: Unpack[JobsWorkdayBoardStreamParams]) -> BinaryIO: ...
    @overload
    def workday_board(self, **params: Unpack[JobsWorkdayBoardTextResponseParams]) -> str: ...
    @overload
    def workday_board(self, **params: Unpack[JobsWorkdayBoardDefaultParams]) -> JobsWorkdayBoardResponse: ...
    @overload
    def workday_job(self, **params: Unpack[JobsWorkdayJobStreamParams]) -> BinaryIO: ...
    @overload
    def workday_job(self, **params: Unpack[JobsWorkdayJobTextResponseParams]) -> str: ...
    @overload
    def workday_job(self, **params: Unpack[JobsWorkdayJobDefaultParams]) -> JobsWorkdayJobResponse: ...
    @overload
    def jobtech_ad(self, **params: Unpack[JobsJobtechAdStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_ad(self, **params: Unpack[JobsJobtechAdTextResponseParams]) -> str: ...
    @overload
    def jobtech_ad(self, **params: Unpack[JobsJobtechAdDefaultParams]) -> JobsJobtechAdResponse: ...
    @overload
    def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteTextResponseParams]) -> str: ...
    @overload
    def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteDefaultParams]) -> JobsJobtechCompleteResponse: ...
    @overload
    def jobtech_search(self, **params: Unpack[JobsJobtechSearchStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_search(self, **params: Unpack[JobsJobtechSearchTextResponseParams]) -> str: ...
    @overload
    def jobtech_search(self, **params: Unpack[JobsJobtechSearchDefaultParams]) -> JobsJobtechSearchResponse: ...
    @overload
    def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteTextResponseParams]) -> str: ...
    @overload
    def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteDefaultParams]) -> JobsJobtechTaxonomyAutocompleteResponse: ...
    @overload
    def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsTextResponseParams]) -> str: ...
    @overload
    def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsDefaultParams]) -> JobsJobtechTaxonomyConceptsResponse: ...
    @overload
    def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesTextResponseParams]) -> str: ...
    @overload
    def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesDefaultParams]) -> JobsJobtechTaxonomyTypesResponse: ...
    @overload
    def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsStreamParams]) -> BinaryIO: ...
    @overload
    def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsTextResponseParams]) -> str: ...
    @overload
    def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsDefaultParams]) -> JobsJobtechTaxonomyVersionsResponse: ...
    @overload
    def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesStreamParams]) -> BinaryIO: ...
    @overload
    def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesTextResponseParams]) -> str: ...
    @overload
    def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesDefaultParams]) -> JobsKarirhubCodesResponse: ...
    @overload
    def karirhub_search(self, **params: Unpack[JobsKarirhubSearchStreamParams]) -> BinaryIO: ...
    @overload
    def karirhub_search(self, **params: Unpack[JobsKarirhubSearchTextResponseParams]) -> str: ...
    @overload
    def karirhub_search(self, **params: Unpack[JobsKarirhubSearchDefaultParams]) -> JobsKarirhubSearchResponse: ...
    @overload
    def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsStreamParams]) -> BinaryIO: ...
    @overload
    def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsTextResponseParams]) -> str: ...
    @overload
    def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsDefaultParams]) -> JobsKarirhubSkillsResponse: ...
    @overload
    def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyStreamParams]) -> BinaryIO: ...
    @overload
    def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyTextResponseParams]) -> str: ...
    @overload
    def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyDefaultParams]) -> JobsKarirhubVacancyResponse: ...
    @overload
    def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobTextResponseParams]) -> str: ...
    @overload
    def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobDefaultParams]) -> JobsMetaJobsJobResponse: ...
    @overload
    def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListStreamParams]) -> BinaryIO: ...
    @overload
    def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListTextResponseParams]) -> str: ...
    @overload
    def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListDefaultParams]) -> JobsMetaJobsListResponse: ...
    @overload
    def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchTextResponseParams]) -> str: ...
    @overload
    def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchDefaultParams]) -> JobsMetaJobsSearchResponse: ...
    @overload
    def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsTextResponseParams]) -> str: ...
    @overload
    def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsDefaultParams]) -> JobsMpsvCodelistsResponse: ...
    @overload
    def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsTextResponseParams]) -> str: ...
    @overload
    def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsDefaultParams]) -> JobsMpsvDistrictsResponse: ...
    @overload
    def mpsv_job(self, **params: Unpack[JobsMpsvJobStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_job(self, **params: Unpack[JobsMpsvJobTextResponseParams]) -> str: ...
    @overload
    def mpsv_job(self, **params: Unpack[JobsMpsvJobDefaultParams]) -> JobsMpsvJobResponse: ...
    @overload
    def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesTextResponseParams]) -> str: ...
    @overload
    def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesDefaultParams]) -> JobsMpsvMunicipalitiesResponse: ...
    @overload
    def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsTextResponseParams]) -> str: ...
    @overload
    def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsDefaultParams]) -> JobsMpsvRegionsResponse: ...
    @overload
    def mpsv_search(self, **params: Unpack[JobsMpsvSearchStreamParams]) -> BinaryIO: ...
    @overload
    def mpsv_search(self, **params: Unpack[JobsMpsvSearchTextResponseParams]) -> str: ...
    @overload
    def mpsv_search(self, **params: Unpack[JobsMpsvSearchDefaultParams]) -> JobsMpsvSearchResponse: ...
    @overload
    def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchDefaultParams]) -> JobsMycareersfutureCompaniesSearchResponse: ...
    @overload
    def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyDefaultParams]) -> JobsMycareersfutureCompanyResponse: ...
    @overload
    def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsDefaultParams]) -> JobsMycareersfutureCompanyJobsResponse: ...
    @overload
    def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobDefaultParams]) -> JobsMycareersfutureJobResponse: ...
    @overload
    def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestDefaultParams]) -> JobsMycareersfutureJobTitlesSuggestResponse: ...
    @overload
    def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchDefaultParams]) -> JobsMycareersfutureSearchResponse: ...
    @overload
    def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersDefaultParams]) -> JobsMycareersfutureSearchFiltersResponse: ...
    @overload
    def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestTextResponseParams]) -> str: ...
    @overload
    def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestDefaultParams]) -> JobsMycareersfutureSkillsSuggestResponse: ...
    @overload
    def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersTextResponseParams]) -> str: ...
    @overload
    def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersDefaultParams]) -> JobsMymsdFiltersResponse: ...
    @overload
    def mymsd_job(self, **params: Unpack[JobsMymsdJobStreamParams]) -> BinaryIO: ...
    @overload
    def mymsd_job(self, **params: Unpack[JobsMymsdJobTextResponseParams]) -> str: ...
    @overload
    def mymsd_job(self, **params: Unpack[JobsMymsdJobDefaultParams]) -> JobsMymsdJobResponse: ...
    @overload
    def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsTextResponseParams]) -> str: ...
    @overload
    def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsDefaultParams]) -> JobsMymsdLocationsResponse: ...
    @overload
    def mymsd_search(self, **params: Unpack[JobsMymsdSearchStreamParams]) -> BinaryIO: ...
    @overload
    def mymsd_search(self, **params: Unpack[JobsMymsdSearchTextResponseParams]) -> str: ...
    @overload
    def mymsd_search(self, **params: Unpack[JobsMymsdSearchDefaultParams]) -> JobsMymsdSearchResponse: ...
    @overload
    def ncs_filters(self, **params: Unpack[JobsNcsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_filters(self, **params: Unpack[JobsNcsFiltersTextResponseParams]) -> str: ...
    @overload
    def ncs_filters(self, **params: Unpack[JobsNcsFiltersDefaultParams]) -> JobsNcsFiltersResponse: ...
    @overload
    def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasTextResponseParams]) -> str: ...
    @overload
    def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasDefaultParams]) -> JobsNcsFunctionalAreasResponse: ...
    @overload
    def ncs_international(self, **params: Unpack[JobsNcsInternationalStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_international(self, **params: Unpack[JobsNcsInternationalTextResponseParams]) -> str: ...
    @overload
    def ncs_international(self, **params: Unpack[JobsNcsInternationalDefaultParams]) -> JobsNcsInternationalResponse: ...
    @overload
    def ncs_job(self, **params: Unpack[JobsNcsJobStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_job(self, **params: Unpack[JobsNcsJobTextResponseParams]) -> str: ...
    @overload
    def ncs_job(self, **params: Unpack[JobsNcsJobDefaultParams]) -> JobsNcsJobResponse: ...
    @overload
    def ncs_search(self, **params: Unpack[JobsNcsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_search(self, **params: Unpack[JobsNcsSearchTextResponseParams]) -> str: ...
    @overload
    def ncs_search(self, **params: Unpack[JobsNcsSearchDefaultParams]) -> JobsNcsSearchResponse: ...
    @overload
    def ncs_suggest(self, **params: Unpack[JobsNcsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def ncs_suggest(self, **params: Unpack[JobsNcsSuggestTextResponseParams]) -> str: ...
    @overload
    def ncs_suggest(self, **params: Unpack[JobsNcsSuggestDefaultParams]) -> JobsNcsSuggestResponse: ...
    @overload
    def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersTextResponseParams]) -> str: ...
    @overload
    def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersDefaultParams]) -> JobsNeaimsFiltersResponse: ...
    @overload
    def neaims_job(self, **params: Unpack[JobsNeaimsJobStreamParams]) -> BinaryIO: ...
    @overload
    def neaims_job(self, **params: Unpack[JobsNeaimsJobTextResponseParams]) -> str: ...
    @overload
    def neaims_job(self, **params: Unpack[JobsNeaimsJobDefaultParams]) -> JobsNeaimsJobResponse: ...
    @overload
    def neaims_search(self, **params: Unpack[JobsNeaimsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def neaims_search(self, **params: Unpack[JobsNeaimsSearchTextResponseParams]) -> str: ...
    @overload
    def neaims_search(self, **params: Unpack[JobsNeaimsSearchDefaultParams]) -> JobsNeaimsSearchResponse: ...
    @overload
    def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarTextResponseParams]) -> str: ...
    @overload
    def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarDefaultParams]) -> JobsNeaimsSimilarResponse: ...
    @overload
    def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesStreamParams]) -> BinaryIO: ...
    @overload
    def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesTextResponseParams]) -> str: ...
    @overload
    def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesDefaultParams]) -> JobsTaiwanjobsCodesResponse: ...
    @overload
    def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersTextResponseParams]) -> str: ...
    @overload
    def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersDefaultParams]) -> JobsTaiwanjobsFiltersResponse: ...
    @overload
    def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobTextResponseParams]) -> str: ...
    @overload
    def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobDefaultParams]) -> JobsTaiwanjobsJobResponse: ...
    @overload
    def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchTextResponseParams]) -> str: ...
    @overload
    def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchDefaultParams]) -> JobsTaiwanjobsSearchResponse: ...
    @overload
    def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobTextResponseParams]) -> str: ...
    @overload
    def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobDefaultParams]) -> JobsTeslaJobsJobResponse: ...
    @overload
    def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListStreamParams]) -> BinaryIO: ...
    @overload
    def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListTextResponseParams]) -> str: ...
    @overload
    def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListDefaultParams]) -> JobsTeslaJobsListResponse: ...
    @overload
    def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesStreamParams]) -> BinaryIO: ...
    @overload
    def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesTextResponseParams]) -> str: ...
    @overload
    def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesDefaultParams]) -> JobsTyomarkkinatoriCodesResponse: ...
    @overload
    def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobStreamParams]) -> BinaryIO: ...
    @overload
    def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobTextResponseParams]) -> str: ...
    @overload
    def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobDefaultParams]) -> JobsTyomarkkinatoriJobResponse: ...
    @overload
    def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsTextResponseParams]) -> str: ...
    @overload
    def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsDefaultParams]) -> JobsTyomarkkinatoriOccupationsResponse: ...
    @overload
    def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchStreamParams]) -> BinaryIO: ...
    @overload
    def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchTextResponseParams]) -> str: ...
    @overload
    def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchDefaultParams]) -> JobsTyomarkkinatoriSearchResponse: ...
    @overload
    def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersTextResponseParams]) -> str: ...
    @overload
    def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersDefaultParams]) -> JobsUsajobsFiltersResponse: ...
    @overload
    def usajobs_job(self, **params: Unpack[JobsUsajobsJobStreamParams]) -> BinaryIO: ...
    @overload
    def usajobs_job(self, **params: Unpack[JobsUsajobsJobTextResponseParams]) -> str: ...
    @overload
    def usajobs_job(self, **params: Unpack[JobsUsajobsJobDefaultParams]) -> JobsUsajobsJobResponse: ...
    @overload
    def usajobs_search(self, **params: Unpack[JobsUsajobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def usajobs_search(self, **params: Unpack[JobsUsajobsSearchTextResponseParams]) -> str: ...
    @overload
    def usajobs_search(self, **params: Unpack[JobsUsajobsSearchDefaultParams]) -> JobsUsajobsSearchResponse: ...
    @overload
    def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestTextResponseParams]) -> str: ...
    @overload
    def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestDefaultParams]) -> JobsUsajobsSuggestResponse: ...
    @overload
    def work24_codes(self, **params: Unpack[JobsWork24CodesStreamParams]) -> BinaryIO: ...
    @overload
    def work24_codes(self, **params: Unpack[JobsWork24CodesTextResponseParams]) -> str: ...
    @overload
    def work24_codes(self, **params: Unpack[JobsWork24CodesDefaultParams]) -> JobsWork24CodesResponse: ...
    @overload
    def work24_filters(self, **params: Unpack[JobsWork24FiltersStreamParams]) -> BinaryIO: ...
    @overload
    def work24_filters(self, **params: Unpack[JobsWork24FiltersTextResponseParams]) -> str: ...
    @overload
    def work24_filters(self, **params: Unpack[JobsWork24FiltersDefaultParams]) -> JobsWork24FiltersResponse: ...
    @overload
    def work24_job(self, **params: Unpack[JobsWork24JobStreamParams]) -> BinaryIO: ...
    @overload
    def work24_job(self, **params: Unpack[JobsWork24JobTextResponseParams]) -> str: ...
    @overload
    def work24_job(self, **params: Unpack[JobsWork24JobDefaultParams]) -> JobsWork24JobResponse: ...
    @overload
    def work24_search(self, **params: Unpack[JobsWork24SearchStreamParams]) -> BinaryIO: ...
    @overload
    def work24_search(self, **params: Unpack[JobsWork24SearchTextResponseParams]) -> str: ...
    @overload
    def work24_search(self, **params: Unpack[JobsWork24SearchDefaultParams]) -> JobsWork24SearchResponse: ...
    @overload
    def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersDefaultParams]) -> JobsWorkforceaustraliaFiltersResponse: ...
    @overload
    def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandDefaultParams]) -> JobsWorkforceaustraliaInDemandResponse: ...
    @overload
    def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobDefaultParams]) -> JobsWorkforceaustraliaJobResponse: ...
    @overload
    def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsDefaultParams]) -> JobsWorkforceaustraliaOccupationsResponse: ...
    @overload
    def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchDefaultParams]) -> JobsWorkforceaustraliaSearchResponse: ...
    @overload
    def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestTextResponseParams]) -> str: ...
    @overload
    def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestDefaultParams]) -> JobsWorkforceaustraliaSuggestResponse: ...

class AsyncJobsClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncJobsClient: ...
    jobs: _AsyncJobsGroup
    @overload
    async def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesDefaultParams]) -> JobsAmazonJobsCategoriesResponse: ...
    @overload
    async def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobTextResponseParams]) -> str: ...
    @overload
    async def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobDefaultParams]) -> JobsAmazonJobsJobResponse: ...
    @overload
    async def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchTextResponseParams]) -> str: ...
    @overload
    async def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchDefaultParams]) -> JobsAmazonJobsSearchResponse: ...
    @overload
    async def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobTextResponseParams]) -> str: ...
    @overload
    async def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobDefaultParams]) -> JobsAppleJobsJobResponse: ...
    @overload
    async def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsTextResponseParams]) -> str: ...
    @overload
    async def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsDefaultParams]) -> JobsAppleJobsLocationsResponse: ...
    @overload
    async def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchTextResponseParams]) -> str: ...
    @overload
    async def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchDefaultParams]) -> JobsAppleJobsSearchResponse: ...
    @overload
    async def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdTextResponseParams]) -> str: ...
    @overload
    async def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdDefaultParams]) -> JobsArbeidsplassenAdResponse: ...
    @overload
    async def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersTextResponseParams]) -> str: ...
    @overload
    async def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersDefaultParams]) -> JobsArbeidsplassenFiltersResponse: ...
    @overload
    async def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsTextResponseParams]) -> str: ...
    @overload
    async def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsDefaultParams]) -> JobsArbeidsplassenLocationsResponse: ...
    @overload
    async def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchTextResponseParams]) -> str: ...
    @overload
    async def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchDefaultParams]) -> JobsArbeidsplassenSearchResponse: ...
    @overload
    async def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerDefaultParams]) -> JobsArbeitsagenturEmployerResponse: ...
    @overload
    async def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersDefaultParams]) -> JobsArbeitsagenturFiltersResponse: ...
    @overload
    async def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsDefaultParams]) -> JobsArbeitsagenturInternshipsResponse: ...
    @overload
    async def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobDefaultParams]) -> JobsArbeitsagenturJobResponse: ...
    @overload
    async def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsDefaultParams]) -> JobsArbeitsagenturJobsResponse: ...
    @overload
    async def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsDefaultParams]) -> JobsArbeitsagenturOccupationsResponse: ...
    @overload
    async def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesDefaultParams]) -> JobsArbeitsagenturPlacesResponse: ...
    @overload
    async def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestDefaultParams]) -> JobsArbeitsagenturSuggestResponse: ...
    @overload
    async def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersTextResponseParams]) -> str: ...
    @overload
    async def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersDefaultParams]) -> JobsBuscadordeempleoFiltersResponse: ...
    @overload
    async def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchTextResponseParams]) -> str: ...
    @overload
    async def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchDefaultParams]) -> JobsBuscadordeempleoSearchResponse: ...
    @overload
    async def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyStreamParams]) -> BinaryIO: ...
    @overload
    async def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyTextResponseParams]) -> str: ...
    @overload
    async def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyDefaultParams]) -> JobsBuscadordeempleoVacancyResponse: ...
    @overload
    async def dpsa_circular(self, **params: Unpack[JobsDpsaCircularStreamParams]) -> BinaryIO: ...
    @overload
    async def dpsa_circular(self, **params: Unpack[JobsDpsaCircularTextResponseParams]) -> str: ...
    @overload
    async def dpsa_circular(self, **params: Unpack[JobsDpsaCircularDefaultParams]) -> JobsDpsaCircularResponse: ...
    @overload
    async def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsStreamParams]) -> BinaryIO: ...
    @overload
    async def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsTextResponseParams]) -> str: ...
    @overload
    async def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsDefaultParams]) -> JobsDpsaCircularsResponse: ...
    @overload
    async def dpsa_post(self, **params: Unpack[JobsDpsaPostStreamParams]) -> BinaryIO: ...
    @overload
    async def dpsa_post(self, **params: Unpack[JobsDpsaPostTextResponseParams]) -> str: ...
    @overload
    async def dpsa_post(self, **params: Unpack[JobsDpsaPostDefaultParams]) -> JobsDpsaPostResponse: ...
    @overload
    async def dpsa_posts(self, **params: Unpack[JobsDpsaPostsStreamParams]) -> BinaryIO: ...
    @overload
    async def dpsa_posts(self, **params: Unpack[JobsDpsaPostsTextResponseParams]) -> str: ...
    @overload
    async def dpsa_posts(self, **params: Unpack[JobsDpsaPostsDefaultParams]) -> JobsDpsaPostsResponse: ...
    @overload
    async def eures_filters(self, **params: Unpack[JobsEuresFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_filters(self, **params: Unpack[JobsEuresFiltersTextResponseParams]) -> str: ...
    @overload
    async def eures_filters(self, **params: Unpack[JobsEuresFiltersDefaultParams]) -> JobsEuresFiltersResponse: ...
    @overload
    async def eures_job(self, **params: Unpack[JobsEuresJobStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_job(self, **params: Unpack[JobsEuresJobTextResponseParams]) -> str: ...
    @overload
    async def eures_job(self, **params: Unpack[JobsEuresJobDefaultParams]) -> JobsEuresJobResponse: ...
    @overload
    async def eures_locations(self, **params: Unpack[JobsEuresLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_locations(self, **params: Unpack[JobsEuresLocationsTextResponseParams]) -> str: ...
    @overload
    async def eures_locations(self, **params: Unpack[JobsEuresLocationsDefaultParams]) -> JobsEuresLocationsResponse: ...
    @overload
    async def eures_occupations(self, **params: Unpack[JobsEuresOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_occupations(self, **params: Unpack[JobsEuresOccupationsTextResponseParams]) -> str: ...
    @overload
    async def eures_occupations(self, **params: Unpack[JobsEuresOccupationsDefaultParams]) -> JobsEuresOccupationsResponse: ...
    @overload
    async def eures_search(self, **params: Unpack[JobsEuresSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_search(self, **params: Unpack[JobsEuresSearchTextResponseParams]) -> str: ...
    @overload
    async def eures_search(self, **params: Unpack[JobsEuresSearchDefaultParams]) -> JobsEuresSearchResponse: ...
    @overload
    async def eures_skills(self, **params: Unpack[JobsEuresSkillsStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_skills(self, **params: Unpack[JobsEuresSkillsTextResponseParams]) -> str: ...
    @overload
    async def eures_skills(self, **params: Unpack[JobsEuresSkillsDefaultParams]) -> JobsEuresSkillsResponse: ...
    @overload
    async def eures_stats(self, **params: Unpack[JobsEuresStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_stats(self, **params: Unpack[JobsEuresStatsTextResponseParams]) -> str: ...
    @overload
    async def eures_stats(self, **params: Unpack[JobsEuresStatsDefaultParams]) -> JobsEuresStatsResponse: ...
    @overload
    async def findajob_filters(self, **params: Unpack[JobsFindajobFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def findajob_filters(self, **params: Unpack[JobsFindajobFiltersTextResponseParams]) -> str: ...
    @overload
    async def findajob_filters(self, **params: Unpack[JobsFindajobFiltersDefaultParams]) -> JobsFindajobFiltersResponse: ...
    @overload
    async def findajob_job(self, **params: Unpack[JobsFindajobJobStreamParams]) -> BinaryIO: ...
    @overload
    async def findajob_job(self, **params: Unpack[JobsFindajobJobTextResponseParams]) -> str: ...
    @overload
    async def findajob_job(self, **params: Unpack[JobsFindajobJobDefaultParams]) -> JobsFindajobJobResponse: ...
    @overload
    async def findajob_locations(self, **params: Unpack[JobsFindajobLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def findajob_locations(self, **params: Unpack[JobsFindajobLocationsTextResponseParams]) -> str: ...
    @overload
    async def findajob_locations(self, **params: Unpack[JobsFindajobLocationsDefaultParams]) -> JobsFindajobLocationsResponse: ...
    @overload
    async def findajob_search(self, **params: Unpack[JobsFindajobSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def findajob_search(self, **params: Unpack[JobsFindajobSearchTextResponseParams]) -> str: ...
    @overload
    async def findajob_search(self, **params: Unpack[JobsFindajobSearchDefaultParams]) -> JobsFindajobSearchResponse: ...
    @overload
    async def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobTextResponseParams]) -> str: ...
    @overload
    async def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobDefaultParams]) -> JobsGoogleJobsJobResponse: ...
    @overload
    async def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchTextResponseParams]) -> str: ...
    @overload
    async def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchDefaultParams]) -> JobsGoogleJobsSearchResponse: ...
    @overload
    async def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesStreamParams]) -> BinaryIO: ...
    @overload
    async def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesTextResponseParams]) -> str: ...
    @overload
    async def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesDefaultParams]) -> JobsHelloworkCodesResponse: ...
    @overload
    async def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersTextResponseParams]) -> str: ...
    @overload
    async def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersDefaultParams]) -> JobsHelloworkFiltersResponse: ...
    @overload
    async def hellowork_job(self, **params: Unpack[JobsHelloworkJobStreamParams]) -> BinaryIO: ...
    @overload
    async def hellowork_job(self, **params: Unpack[JobsHelloworkJobTextResponseParams]) -> str: ...
    @overload
    async def hellowork_job(self, **params: Unpack[JobsHelloworkJobDefaultParams]) -> JobsHelloworkJobResponse: ...
    @overload
    async def hellowork_search(self, **params: Unpack[JobsHelloworkSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def hellowork_search(self, **params: Unpack[JobsHelloworkSearchTextResponseParams]) -> str: ...
    @overload
    async def hellowork_search(self, **params: Unpack[JobsHelloworkSearchDefaultParams]) -> JobsHelloworkSearchResponse: ...
    @overload
    async def hkies_filters(self, **params: Unpack[JobsHkiesFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def hkies_filters(self, **params: Unpack[JobsHkiesFiltersTextResponseParams]) -> str: ...
    @overload
    async def hkies_filters(self, **params: Unpack[JobsHkiesFiltersDefaultParams]) -> JobsHkiesFiltersResponse: ...
    @overload
    async def hkies_job(self, **params: Unpack[JobsHkiesJobStreamParams]) -> BinaryIO: ...
    @overload
    async def hkies_job(self, **params: Unpack[JobsHkiesJobTextResponseParams]) -> str: ...
    @overload
    async def hkies_job(self, **params: Unpack[JobsHkiesJobDefaultParams]) -> JobsHkiesJobResponse: ...
    @overload
    async def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesStreamParams]) -> BinaryIO: ...
    @overload
    async def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesTextResponseParams]) -> str: ...
    @overload
    async def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesDefaultParams]) -> JobsHkiesJobTitlesResponse: ...
    @overload
    async def hkies_search(self, **params: Unpack[JobsHkiesSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def hkies_search(self, **params: Unpack[JobsHkiesSearchTextResponseParams]) -> str: ...
    @overload
    async def hkies_search(self, **params: Unpack[JobsHkiesSearchDefaultParams]) -> JobsHkiesSearchResponse: ...
    @overload
    async def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersTextResponseParams]) -> str: ...
    @overload
    async def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersDefaultParams]) -> JobsIbmJobsFiltersResponse: ...
    @overload
    async def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobTextResponseParams]) -> str: ...
    @overload
    async def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobDefaultParams]) -> JobsIbmJobsJobResponse: ...
    @overload
    async def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchTextResponseParams]) -> str: ...
    @overload
    async def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchDefaultParams]) -> JobsIbmJobsSearchResponse: ...
    @overload
    async def indeed_countries(self, **params: Unpack[JobsIndeedCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def indeed_countries(self, **params: Unpack[JobsIndeedCountriesTextResponseParams]) -> str: ...
    @overload
    async def indeed_countries(self, **params: Unpack[JobsIndeedCountriesDefaultParams]) -> JobsIndeedCountriesResponse: ...
    @overload
    async def indeed_job(self, **params: Unpack[JobsIndeedJobStreamParams]) -> BinaryIO: ...
    @overload
    async def indeed_job(self, **params: Unpack[JobsIndeedJobTextResponseParams]) -> str: ...
    @overload
    async def indeed_job(self, **params: Unpack[JobsIndeedJobDefaultParams]) -> JobsIndeedJobResponse: ...
    @overload
    async def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestTextResponseParams]) -> str: ...
    @overload
    async def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestDefaultParams]) -> JobsIndeedLocationsSuggestResponse: ...
    @overload
    async def indeed_search(self, **params: Unpack[JobsIndeedSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def indeed_search(self, **params: Unpack[JobsIndeedSearchTextResponseParams]) -> str: ...
    @overload
    async def indeed_search(self, **params: Unpack[JobsIndeedSearchDefaultParams]) -> JobsIndeedSearchResponse: ...
    @overload
    async def iskur_districts(self, **params: Unpack[JobsIskurDistrictsStreamParams]) -> BinaryIO: ...
    @overload
    async def iskur_districts(self, **params: Unpack[JobsIskurDistrictsTextResponseParams]) -> str: ...
    @overload
    async def iskur_districts(self, **params: Unpack[JobsIskurDistrictsDefaultParams]) -> JobsIskurDistrictsResponse: ...
    @overload
    async def iskur_filters(self, **params: Unpack[JobsIskurFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def iskur_filters(self, **params: Unpack[JobsIskurFiltersTextResponseParams]) -> str: ...
    @overload
    async def iskur_filters(self, **params: Unpack[JobsIskurFiltersDefaultParams]) -> JobsIskurFiltersResponse: ...
    @overload
    async def iskur_job(self, **params: Unpack[JobsIskurJobStreamParams]) -> BinaryIO: ...
    @overload
    async def iskur_job(self, **params: Unpack[JobsIskurJobTextResponseParams]) -> str: ...
    @overload
    async def iskur_job(self, **params: Unpack[JobsIskurJobDefaultParams]) -> JobsIskurJobResponse: ...
    @overload
    async def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    async def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsTextResponseParams]) -> str: ...
    @overload
    async def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsDefaultParams]) -> JobsIskurOccupationsResponse: ...
    @overload
    async def iskur_search(self, **params: Unpack[JobsIskurSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def iskur_search(self, **params: Unpack[JobsIskurSearchTextResponseParams]) -> str: ...
    @overload
    async def iskur_search(self, **params: Unpack[JobsIskurSearchDefaultParams]) -> JobsIskurSearchResponse: ...
    @overload
    async def jobbank_job(self, **params: Unpack[JobsJobbankJobStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_job(self, **params: Unpack[JobsJobbankJobTextResponseParams]) -> str: ...
    @overload
    async def jobbank_job(self, **params: Unpack[JobsJobbankJobDefaultParams]) -> JobsJobbankJobResponse: ...
    @overload
    async def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestTextResponseParams]) -> str: ...
    @overload
    async def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestDefaultParams]) -> JobsJobbankJobTitlesSuggestResponse: ...
    @overload
    async def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyTextResponseParams]) -> str: ...
    @overload
    async def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyDefaultParams]) -> JobsJobbankJobHowToApplyResponse: ...
    @overload
    async def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestTextResponseParams]) -> str: ...
    @overload
    async def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestDefaultParams]) -> JobsJobbankLocationsSuggestResponse: ...
    @overload
    async def jobbank_search(self, **params: Unpack[JobsJobbankSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_search(self, **params: Unpack[JobsJobbankSearchTextResponseParams]) -> str: ...
    @overload
    async def jobbank_search(self, **params: Unpack[JobsJobbankSearchDefaultParams]) -> JobsJobbankSearchResponse: ...
    @overload
    async def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsTextResponseParams]) -> str: ...
    @overload
    async def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsDefaultParams]) -> JobsJobbankSearchFacetsResponse: ...
    @overload
    async def jobroom_job(self, **params: Unpack[JobsJobroomJobStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_job(self, **params: Unpack[JobsJobroomJobTextResponseParams]) -> str: ...
    @overload
    async def jobroom_job(self, **params: Unpack[JobsJobroomJobDefaultParams]) -> JobsJobroomJobResponse: ...
    @overload
    async def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestTextResponseParams]) -> str: ...
    @overload
    async def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestDefaultParams]) -> JobsJobroomLocalitiesSuggestResponse: ...
    @overload
    async def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsTextResponseParams]) -> str: ...
    @overload
    async def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsDefaultParams]) -> JobsJobroomOccupationLabelsResponse: ...
    @overload
    async def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestTextResponseParams]) -> str: ...
    @overload
    async def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestDefaultParams]) -> JobsJobroomOccupationsSuggestResponse: ...
    @overload
    async def jobroom_search(self, **params: Unpack[JobsJobroomSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_search(self, **params: Unpack[JobsJobroomSearchTextResponseParams]) -> str: ...
    @overload
    async def jobroom_search(self, **params: Unpack[JobsJobroomSearchDefaultParams]) -> JobsJobroomSearchResponse: ...
    @overload
    async def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersTextResponseParams]) -> str: ...
    @overload
    async def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersDefaultParams]) -> JobsJobroomSearchFiltersResponse: ...
    @overload
    async def ashby_board(self, **params: Unpack[JobsAshbyBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def ashby_board(self, **params: Unpack[JobsAshbyBoardTextResponseParams]) -> str: ...
    @overload
    async def ashby_board(self, **params: Unpack[JobsAshbyBoardDefaultParams]) -> JobsAshbyBoardResponse: ...
    @overload
    async def company_search(self, **params: Unpack[JobsCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def company_search(self, **params: Unpack[JobsCompanySearchTextResponseParams]) -> str: ...
    @overload
    async def company_search(self, **params: Unpack[JobsCompanySearchDefaultParams]) -> JobsCompanySearchResponse: ...
    @overload
    async def eightfold_board(self, **params: Unpack[JobsEightfoldBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def eightfold_board(self, **params: Unpack[JobsEightfoldBoardTextResponseParams]) -> str: ...
    @overload
    async def eightfold_board(self, **params: Unpack[JobsEightfoldBoardDefaultParams]) -> JobsEightfoldBoardResponse: ...
    @overload
    async def eightfold_job(self, **params: Unpack[JobsEightfoldJobStreamParams]) -> BinaryIO: ...
    @overload
    async def eightfold_job(self, **params: Unpack[JobsEightfoldJobTextResponseParams]) -> str: ...
    @overload
    async def eightfold_job(self, **params: Unpack[JobsEightfoldJobDefaultParams]) -> JobsEightfoldJobResponse: ...
    @overload
    async def gem_board(self, **params: Unpack[JobsGemBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def gem_board(self, **params: Unpack[JobsGemBoardTextResponseParams]) -> str: ...
    @overload
    async def gem_board(self, **params: Unpack[JobsGemBoardDefaultParams]) -> JobsGemBoardResponse: ...
    @overload
    async def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardTextResponseParams]) -> str: ...
    @overload
    async def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardDefaultParams]) -> JobsGreenhouseBoardResponse: ...
    @overload
    async def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobStreamParams]) -> BinaryIO: ...
    @overload
    async def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobTextResponseParams]) -> str: ...
    @overload
    async def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobDefaultParams]) -> JobsGreenhouseJobResponse: ...
    @overload
    async def gupy_board(self, **params: Unpack[JobsGupyBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def gupy_board(self, **params: Unpack[JobsGupyBoardTextResponseParams]) -> str: ...
    @overload
    async def gupy_board(self, **params: Unpack[JobsGupyBoardDefaultParams]) -> JobsGupyBoardResponse: ...
    @overload
    async def gupy_job(self, **params: Unpack[JobsGupyJobStreamParams]) -> BinaryIO: ...
    @overload
    async def gupy_job(self, **params: Unpack[JobsGupyJobTextResponseParams]) -> str: ...
    @overload
    async def gupy_job(self, **params: Unpack[JobsGupyJobDefaultParams]) -> JobsGupyJobResponse: ...
    @overload
    async def hiring_signals(self, **params: Unpack[JobsHiringSignalsStreamParams]) -> BinaryIO: ...
    @overload
    async def hiring_signals(self, **params: Unpack[JobsHiringSignalsTextResponseParams]) -> str: ...
    @overload
    async def hiring_signals(self, **params: Unpack[JobsHiringSignalsDefaultParams]) -> JobsHiringSignalsResponse: ...
    @overload
    async def icims_board(self, **params: Unpack[JobsIcimsBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def icims_board(self, **params: Unpack[JobsIcimsBoardTextResponseParams]) -> str: ...
    @overload
    async def icims_board(self, **params: Unpack[JobsIcimsBoardDefaultParams]) -> JobsIcimsBoardResponse: ...
    @overload
    async def icims_job(self, **params: Unpack[JobsIcimsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def icims_job(self, **params: Unpack[JobsIcimsJobTextResponseParams]) -> str: ...
    @overload
    async def icims_job(self, **params: Unpack[JobsIcimsJobDefaultParams]) -> JobsIcimsJobResponse: ...
    @overload
    async def lever_posting(self, **params: Unpack[JobsLeverPostingStreamParams]) -> BinaryIO: ...
    @overload
    async def lever_posting(self, **params: Unpack[JobsLeverPostingTextResponseParams]) -> str: ...
    @overload
    async def lever_posting(self, **params: Unpack[JobsLeverPostingDefaultParams]) -> JobsLeverPostingResponse: ...
    @overload
    async def lever_postings(self, **params: Unpack[JobsLeverPostingsStreamParams]) -> BinaryIO: ...
    @overload
    async def lever_postings(self, **params: Unpack[JobsLeverPostingsTextResponseParams]) -> str: ...
    @overload
    async def lever_postings(self, **params: Unpack[JobsLeverPostingsDefaultParams]) -> JobsLeverPostingsResponse: ...
    @overload
    async def oracle_board(self, **params: Unpack[JobsOracleBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def oracle_board(self, **params: Unpack[JobsOracleBoardTextResponseParams]) -> str: ...
    @overload
    async def oracle_board(self, **params: Unpack[JobsOracleBoardDefaultParams]) -> JobsOracleBoardResponse: ...
    @overload
    async def oracle_job(self, **params: Unpack[JobsOracleJobStreamParams]) -> BinaryIO: ...
    @overload
    async def oracle_job(self, **params: Unpack[JobsOracleJobTextResponseParams]) -> str: ...
    @overload
    async def oracle_job(self, **params: Unpack[JobsOracleJobDefaultParams]) -> JobsOracleJobResponse: ...
    @overload
    async def personio_feed(self, **params: Unpack[JobsPersonioFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def personio_feed(self, **params: Unpack[JobsPersonioFeedTextResponseParams]) -> str: ...
    @overload
    async def personio_feed(self, **params: Unpack[JobsPersonioFeedDefaultParams]) -> JobsPersonioFeedResponse: ...
    @overload
    async def phenom_board(self, **params: Unpack[JobsPhenomBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def phenom_board(self, **params: Unpack[JobsPhenomBoardTextResponseParams]) -> str: ...
    @overload
    async def phenom_board(self, **params: Unpack[JobsPhenomBoardDefaultParams]) -> JobsPhenomBoardResponse: ...
    @overload
    async def phenom_job(self, **params: Unpack[JobsPhenomJobStreamParams]) -> BinaryIO: ...
    @overload
    async def phenom_job(self, **params: Unpack[JobsPhenomJobTextResponseParams]) -> str: ...
    @overload
    async def phenom_job(self, **params: Unpack[JobsPhenomJobDefaultParams]) -> JobsPhenomJobResponse: ...
    @overload
    async def pinpoint_board(self, **params: Unpack[JobsPinpointBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def pinpoint_board(self, **params: Unpack[JobsPinpointBoardTextResponseParams]) -> str: ...
    @overload
    async def pinpoint_board(self, **params: Unpack[JobsPinpointBoardDefaultParams]) -> JobsPinpointBoardResponse: ...
    @overload
    async def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferStreamParams]) -> BinaryIO: ...
    @overload
    async def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferTextResponseParams]) -> str: ...
    @overload
    async def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferDefaultParams]) -> JobsRecruiteeOfferResponse: ...
    @overload
    async def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersTextResponseParams]) -> str: ...
    @overload
    async def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersDefaultParams]) -> JobsRecruiteeOffersResponse: ...
    @overload
    async def rippling_board(self, **params: Unpack[JobsRipplingBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def rippling_board(self, **params: Unpack[JobsRipplingBoardTextResponseParams]) -> str: ...
    @overload
    async def rippling_board(self, **params: Unpack[JobsRipplingBoardDefaultParams]) -> JobsRipplingBoardResponse: ...
    @overload
    async def rippling_job(self, **params: Unpack[JobsRipplingJobStreamParams]) -> BinaryIO: ...
    @overload
    async def rippling_job(self, **params: Unpack[JobsRipplingJobTextResponseParams]) -> str: ...
    @overload
    async def rippling_job(self, **params: Unpack[JobsRipplingJobDefaultParams]) -> JobsRipplingJobResponse: ...
    @overload
    async def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingStreamParams]) -> BinaryIO: ...
    @overload
    async def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingTextResponseParams]) -> str: ...
    @overload
    async def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingDefaultParams]) -> JobsSmartrecruitersPostingResponse: ...
    @overload
    async def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsStreamParams]) -> BinaryIO: ...
    @overload
    async def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsTextResponseParams]) -> str: ...
    @overload
    async def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsDefaultParams]) -> JobsSmartrecruitersPostingsResponse: ...
    @overload
    async def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsStreamParams]) -> BinaryIO: ...
    @overload
    async def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsTextResponseParams]) -> str: ...
    @overload
    async def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsDefaultParams]) -> JobsTeamtailorJobsResponse: ...
    @overload
    async def ukg_board(self, **params: Unpack[JobsUkgBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def ukg_board(self, **params: Unpack[JobsUkgBoardTextResponseParams]) -> str: ...
    @overload
    async def ukg_board(self, **params: Unpack[JobsUkgBoardDefaultParams]) -> JobsUkgBoardResponse: ...
    @overload
    async def workable_posting(self, **params: Unpack[JobsWorkablePostingStreamParams]) -> BinaryIO: ...
    @overload
    async def workable_posting(self, **params: Unpack[JobsWorkablePostingTextResponseParams]) -> str: ...
    @overload
    async def workable_posting(self, **params: Unpack[JobsWorkablePostingDefaultParams]) -> JobsWorkablePostingResponse: ...
    @overload
    async def workable_postings(self, **params: Unpack[JobsWorkablePostingsStreamParams]) -> BinaryIO: ...
    @overload
    async def workable_postings(self, **params: Unpack[JobsWorkablePostingsTextResponseParams]) -> str: ...
    @overload
    async def workable_postings(self, **params: Unpack[JobsWorkablePostingsDefaultParams]) -> JobsWorkablePostingsResponse: ...
    @overload
    async def workday_board(self, **params: Unpack[JobsWorkdayBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def workday_board(self, **params: Unpack[JobsWorkdayBoardTextResponseParams]) -> str: ...
    @overload
    async def workday_board(self, **params: Unpack[JobsWorkdayBoardDefaultParams]) -> JobsWorkdayBoardResponse: ...
    @overload
    async def workday_job(self, **params: Unpack[JobsWorkdayJobStreamParams]) -> BinaryIO: ...
    @overload
    async def workday_job(self, **params: Unpack[JobsWorkdayJobTextResponseParams]) -> str: ...
    @overload
    async def workday_job(self, **params: Unpack[JobsWorkdayJobDefaultParams]) -> JobsWorkdayJobResponse: ...
    @overload
    async def jobtech_ad(self, **params: Unpack[JobsJobtechAdStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_ad(self, **params: Unpack[JobsJobtechAdTextResponseParams]) -> str: ...
    @overload
    async def jobtech_ad(self, **params: Unpack[JobsJobtechAdDefaultParams]) -> JobsJobtechAdResponse: ...
    @overload
    async def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteTextResponseParams]) -> str: ...
    @overload
    async def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteDefaultParams]) -> JobsJobtechCompleteResponse: ...
    @overload
    async def jobtech_search(self, **params: Unpack[JobsJobtechSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_search(self, **params: Unpack[JobsJobtechSearchTextResponseParams]) -> str: ...
    @overload
    async def jobtech_search(self, **params: Unpack[JobsJobtechSearchDefaultParams]) -> JobsJobtechSearchResponse: ...
    @overload
    async def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteDefaultParams]) -> JobsJobtechTaxonomyAutocompleteResponse: ...
    @overload
    async def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsTextResponseParams]) -> str: ...
    @overload
    async def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsDefaultParams]) -> JobsJobtechTaxonomyConceptsResponse: ...
    @overload
    async def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesTextResponseParams]) -> str: ...
    @overload
    async def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesDefaultParams]) -> JobsJobtechTaxonomyTypesResponse: ...
    @overload
    async def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsTextResponseParams]) -> str: ...
    @overload
    async def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsDefaultParams]) -> JobsJobtechTaxonomyVersionsResponse: ...
    @overload
    async def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesStreamParams]) -> BinaryIO: ...
    @overload
    async def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesTextResponseParams]) -> str: ...
    @overload
    async def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesDefaultParams]) -> JobsKarirhubCodesResponse: ...
    @overload
    async def karirhub_search(self, **params: Unpack[JobsKarirhubSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def karirhub_search(self, **params: Unpack[JobsKarirhubSearchTextResponseParams]) -> str: ...
    @overload
    async def karirhub_search(self, **params: Unpack[JobsKarirhubSearchDefaultParams]) -> JobsKarirhubSearchResponse: ...
    @overload
    async def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsStreamParams]) -> BinaryIO: ...
    @overload
    async def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsTextResponseParams]) -> str: ...
    @overload
    async def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsDefaultParams]) -> JobsKarirhubSkillsResponse: ...
    @overload
    async def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyStreamParams]) -> BinaryIO: ...
    @overload
    async def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyTextResponseParams]) -> str: ...
    @overload
    async def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyDefaultParams]) -> JobsKarirhubVacancyResponse: ...
    @overload
    async def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobTextResponseParams]) -> str: ...
    @overload
    async def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobDefaultParams]) -> JobsMetaJobsJobResponse: ...
    @overload
    async def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListStreamParams]) -> BinaryIO: ...
    @overload
    async def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListTextResponseParams]) -> str: ...
    @overload
    async def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListDefaultParams]) -> JobsMetaJobsListResponse: ...
    @overload
    async def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchTextResponseParams]) -> str: ...
    @overload
    async def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchDefaultParams]) -> JobsMetaJobsSearchResponse: ...
    @overload
    async def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsTextResponseParams]) -> str: ...
    @overload
    async def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsDefaultParams]) -> JobsMpsvCodelistsResponse: ...
    @overload
    async def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsTextResponseParams]) -> str: ...
    @overload
    async def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsDefaultParams]) -> JobsMpsvDistrictsResponse: ...
    @overload
    async def mpsv_job(self, **params: Unpack[JobsMpsvJobStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_job(self, **params: Unpack[JobsMpsvJobTextResponseParams]) -> str: ...
    @overload
    async def mpsv_job(self, **params: Unpack[JobsMpsvJobDefaultParams]) -> JobsMpsvJobResponse: ...
    @overload
    async def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesTextResponseParams]) -> str: ...
    @overload
    async def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesDefaultParams]) -> JobsMpsvMunicipalitiesResponse: ...
    @overload
    async def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsTextResponseParams]) -> str: ...
    @overload
    async def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsDefaultParams]) -> JobsMpsvRegionsResponse: ...
    @overload
    async def mpsv_search(self, **params: Unpack[JobsMpsvSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_search(self, **params: Unpack[JobsMpsvSearchTextResponseParams]) -> str: ...
    @overload
    async def mpsv_search(self, **params: Unpack[JobsMpsvSearchDefaultParams]) -> JobsMpsvSearchResponse: ...
    @overload
    async def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchDefaultParams]) -> JobsMycareersfutureCompaniesSearchResponse: ...
    @overload
    async def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyDefaultParams]) -> JobsMycareersfutureCompanyResponse: ...
    @overload
    async def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsDefaultParams]) -> JobsMycareersfutureCompanyJobsResponse: ...
    @overload
    async def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobDefaultParams]) -> JobsMycareersfutureJobResponse: ...
    @overload
    async def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestDefaultParams]) -> JobsMycareersfutureJobTitlesSuggestResponse: ...
    @overload
    async def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchDefaultParams]) -> JobsMycareersfutureSearchResponse: ...
    @overload
    async def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersDefaultParams]) -> JobsMycareersfutureSearchFiltersResponse: ...
    @overload
    async def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestDefaultParams]) -> JobsMycareersfutureSkillsSuggestResponse: ...
    @overload
    async def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersTextResponseParams]) -> str: ...
    @overload
    async def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersDefaultParams]) -> JobsMymsdFiltersResponse: ...
    @overload
    async def mymsd_job(self, **params: Unpack[JobsMymsdJobStreamParams]) -> BinaryIO: ...
    @overload
    async def mymsd_job(self, **params: Unpack[JobsMymsdJobTextResponseParams]) -> str: ...
    @overload
    async def mymsd_job(self, **params: Unpack[JobsMymsdJobDefaultParams]) -> JobsMymsdJobResponse: ...
    @overload
    async def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsTextResponseParams]) -> str: ...
    @overload
    async def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsDefaultParams]) -> JobsMymsdLocationsResponse: ...
    @overload
    async def mymsd_search(self, **params: Unpack[JobsMymsdSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def mymsd_search(self, **params: Unpack[JobsMymsdSearchTextResponseParams]) -> str: ...
    @overload
    async def mymsd_search(self, **params: Unpack[JobsMymsdSearchDefaultParams]) -> JobsMymsdSearchResponse: ...
    @overload
    async def ncs_filters(self, **params: Unpack[JobsNcsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_filters(self, **params: Unpack[JobsNcsFiltersTextResponseParams]) -> str: ...
    @overload
    async def ncs_filters(self, **params: Unpack[JobsNcsFiltersDefaultParams]) -> JobsNcsFiltersResponse: ...
    @overload
    async def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasTextResponseParams]) -> str: ...
    @overload
    async def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasDefaultParams]) -> JobsNcsFunctionalAreasResponse: ...
    @overload
    async def ncs_international(self, **params: Unpack[JobsNcsInternationalStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_international(self, **params: Unpack[JobsNcsInternationalTextResponseParams]) -> str: ...
    @overload
    async def ncs_international(self, **params: Unpack[JobsNcsInternationalDefaultParams]) -> JobsNcsInternationalResponse: ...
    @overload
    async def ncs_job(self, **params: Unpack[JobsNcsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_job(self, **params: Unpack[JobsNcsJobTextResponseParams]) -> str: ...
    @overload
    async def ncs_job(self, **params: Unpack[JobsNcsJobDefaultParams]) -> JobsNcsJobResponse: ...
    @overload
    async def ncs_search(self, **params: Unpack[JobsNcsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_search(self, **params: Unpack[JobsNcsSearchTextResponseParams]) -> str: ...
    @overload
    async def ncs_search(self, **params: Unpack[JobsNcsSearchDefaultParams]) -> JobsNcsSearchResponse: ...
    @overload
    async def ncs_suggest(self, **params: Unpack[JobsNcsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_suggest(self, **params: Unpack[JobsNcsSuggestTextResponseParams]) -> str: ...
    @overload
    async def ncs_suggest(self, **params: Unpack[JobsNcsSuggestDefaultParams]) -> JobsNcsSuggestResponse: ...
    @overload
    async def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersTextResponseParams]) -> str: ...
    @overload
    async def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersDefaultParams]) -> JobsNeaimsFiltersResponse: ...
    @overload
    async def neaims_job(self, **params: Unpack[JobsNeaimsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def neaims_job(self, **params: Unpack[JobsNeaimsJobTextResponseParams]) -> str: ...
    @overload
    async def neaims_job(self, **params: Unpack[JobsNeaimsJobDefaultParams]) -> JobsNeaimsJobResponse: ...
    @overload
    async def neaims_search(self, **params: Unpack[JobsNeaimsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def neaims_search(self, **params: Unpack[JobsNeaimsSearchTextResponseParams]) -> str: ...
    @overload
    async def neaims_search(self, **params: Unpack[JobsNeaimsSearchDefaultParams]) -> JobsNeaimsSearchResponse: ...
    @overload
    async def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarTextResponseParams]) -> str: ...
    @overload
    async def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarDefaultParams]) -> JobsNeaimsSimilarResponse: ...
    @overload
    async def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesStreamParams]) -> BinaryIO: ...
    @overload
    async def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesTextResponseParams]) -> str: ...
    @overload
    async def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesDefaultParams]) -> JobsTaiwanjobsCodesResponse: ...
    @overload
    async def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersTextResponseParams]) -> str: ...
    @overload
    async def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersDefaultParams]) -> JobsTaiwanjobsFiltersResponse: ...
    @overload
    async def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobTextResponseParams]) -> str: ...
    @overload
    async def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobDefaultParams]) -> JobsTaiwanjobsJobResponse: ...
    @overload
    async def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchTextResponseParams]) -> str: ...
    @overload
    async def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchDefaultParams]) -> JobsTaiwanjobsSearchResponse: ...
    @overload
    async def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobTextResponseParams]) -> str: ...
    @overload
    async def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobDefaultParams]) -> JobsTeslaJobsJobResponse: ...
    @overload
    async def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListStreamParams]) -> BinaryIO: ...
    @overload
    async def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListTextResponseParams]) -> str: ...
    @overload
    async def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListDefaultParams]) -> JobsTeslaJobsListResponse: ...
    @overload
    async def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesStreamParams]) -> BinaryIO: ...
    @overload
    async def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesTextResponseParams]) -> str: ...
    @overload
    async def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesDefaultParams]) -> JobsTyomarkkinatoriCodesResponse: ...
    @overload
    async def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobStreamParams]) -> BinaryIO: ...
    @overload
    async def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobTextResponseParams]) -> str: ...
    @overload
    async def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobDefaultParams]) -> JobsTyomarkkinatoriJobResponse: ...
    @overload
    async def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    async def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsTextResponseParams]) -> str: ...
    @overload
    async def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsDefaultParams]) -> JobsTyomarkkinatoriOccupationsResponse: ...
    @overload
    async def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchTextResponseParams]) -> str: ...
    @overload
    async def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchDefaultParams]) -> JobsTyomarkkinatoriSearchResponse: ...
    @overload
    async def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersTextResponseParams]) -> str: ...
    @overload
    async def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersDefaultParams]) -> JobsUsajobsFiltersResponse: ...
    @overload
    async def usajobs_job(self, **params: Unpack[JobsUsajobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def usajobs_job(self, **params: Unpack[JobsUsajobsJobTextResponseParams]) -> str: ...
    @overload
    async def usajobs_job(self, **params: Unpack[JobsUsajobsJobDefaultParams]) -> JobsUsajobsJobResponse: ...
    @overload
    async def usajobs_search(self, **params: Unpack[JobsUsajobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def usajobs_search(self, **params: Unpack[JobsUsajobsSearchTextResponseParams]) -> str: ...
    @overload
    async def usajobs_search(self, **params: Unpack[JobsUsajobsSearchDefaultParams]) -> JobsUsajobsSearchResponse: ...
    @overload
    async def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestTextResponseParams]) -> str: ...
    @overload
    async def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestDefaultParams]) -> JobsUsajobsSuggestResponse: ...
    @overload
    async def work24_codes(self, **params: Unpack[JobsWork24CodesStreamParams]) -> BinaryIO: ...
    @overload
    async def work24_codes(self, **params: Unpack[JobsWork24CodesTextResponseParams]) -> str: ...
    @overload
    async def work24_codes(self, **params: Unpack[JobsWork24CodesDefaultParams]) -> JobsWork24CodesResponse: ...
    @overload
    async def work24_filters(self, **params: Unpack[JobsWork24FiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def work24_filters(self, **params: Unpack[JobsWork24FiltersTextResponseParams]) -> str: ...
    @overload
    async def work24_filters(self, **params: Unpack[JobsWork24FiltersDefaultParams]) -> JobsWork24FiltersResponse: ...
    @overload
    async def work24_job(self, **params: Unpack[JobsWork24JobStreamParams]) -> BinaryIO: ...
    @overload
    async def work24_job(self, **params: Unpack[JobsWork24JobTextResponseParams]) -> str: ...
    @overload
    async def work24_job(self, **params: Unpack[JobsWork24JobDefaultParams]) -> JobsWork24JobResponse: ...
    @overload
    async def work24_search(self, **params: Unpack[JobsWork24SearchStreamParams]) -> BinaryIO: ...
    @overload
    async def work24_search(self, **params: Unpack[JobsWork24SearchTextResponseParams]) -> str: ...
    @overload
    async def work24_search(self, **params: Unpack[JobsWork24SearchDefaultParams]) -> JobsWork24SearchResponse: ...
    @overload
    async def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersDefaultParams]) -> JobsWorkforceaustraliaFiltersResponse: ...
    @overload
    async def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandDefaultParams]) -> JobsWorkforceaustraliaInDemandResponse: ...
    @overload
    async def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobDefaultParams]) -> JobsWorkforceaustraliaJobResponse: ...
    @overload
    async def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsDefaultParams]) -> JobsWorkforceaustraliaOccupationsResponse: ...
    @overload
    async def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchDefaultParams]) -> JobsWorkforceaustraliaSearchResponse: ...
    @overload
    async def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestDefaultParams]) -> JobsWorkforceaustraliaSuggestResponse: ...

class _AsyncJobsGroup:
    @overload
    async def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def amazon_jobs_categories(self, **params: Unpack[JobsAmazonJobsCategoriesDefaultParams]) -> JobsAmazonJobsCategoriesResponse: ...
    @overload
    async def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobTextResponseParams]) -> str: ...
    @overload
    async def amazon_jobs_job(self, **params: Unpack[JobsAmazonJobsJobDefaultParams]) -> JobsAmazonJobsJobResponse: ...
    @overload
    async def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchTextResponseParams]) -> str: ...
    @overload
    async def amazon_jobs_search(self, **params: Unpack[JobsAmazonJobsSearchDefaultParams]) -> JobsAmazonJobsSearchResponse: ...
    @overload
    async def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobTextResponseParams]) -> str: ...
    @overload
    async def apple_jobs_job(self, **params: Unpack[JobsAppleJobsJobDefaultParams]) -> JobsAppleJobsJobResponse: ...
    @overload
    async def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsTextResponseParams]) -> str: ...
    @overload
    async def apple_jobs_locations(self, **params: Unpack[JobsAppleJobsLocationsDefaultParams]) -> JobsAppleJobsLocationsResponse: ...
    @overload
    async def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchTextResponseParams]) -> str: ...
    @overload
    async def apple_jobs_search(self, **params: Unpack[JobsAppleJobsSearchDefaultParams]) -> JobsAppleJobsSearchResponse: ...
    @overload
    async def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdTextResponseParams]) -> str: ...
    @overload
    async def arbeidsplassen_ad(self, **params: Unpack[JobsArbeidsplassenAdDefaultParams]) -> JobsArbeidsplassenAdResponse: ...
    @overload
    async def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersTextResponseParams]) -> str: ...
    @overload
    async def arbeidsplassen_filters(self, **params: Unpack[JobsArbeidsplassenFiltersDefaultParams]) -> JobsArbeidsplassenFiltersResponse: ...
    @overload
    async def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsTextResponseParams]) -> str: ...
    @overload
    async def arbeidsplassen_locations(self, **params: Unpack[JobsArbeidsplassenLocationsDefaultParams]) -> JobsArbeidsplassenLocationsResponse: ...
    @overload
    async def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchTextResponseParams]) -> str: ...
    @overload
    async def arbeidsplassen_search(self, **params: Unpack[JobsArbeidsplassenSearchDefaultParams]) -> JobsArbeidsplassenSearchResponse: ...
    @overload
    async def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_employer(self, **params: Unpack[JobsArbeitsagenturEmployerDefaultParams]) -> JobsArbeitsagenturEmployerResponse: ...
    @overload
    async def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_filters(self, **params: Unpack[JobsArbeitsagenturFiltersDefaultParams]) -> JobsArbeitsagenturFiltersResponse: ...
    @overload
    async def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_internships(self, **params: Unpack[JobsArbeitsagenturInternshipsDefaultParams]) -> JobsArbeitsagenturInternshipsResponse: ...
    @overload
    async def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_job(self, **params: Unpack[JobsArbeitsagenturJobDefaultParams]) -> JobsArbeitsagenturJobResponse: ...
    @overload
    async def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_jobs(self, **params: Unpack[JobsArbeitsagenturJobsDefaultParams]) -> JobsArbeitsagenturJobsResponse: ...
    @overload
    async def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_occupations(self, **params: Unpack[JobsArbeitsagenturOccupationsDefaultParams]) -> JobsArbeitsagenturOccupationsResponse: ...
    @overload
    async def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_places(self, **params: Unpack[JobsArbeitsagenturPlacesDefaultParams]) -> JobsArbeitsagenturPlacesResponse: ...
    @overload
    async def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestTextResponseParams]) -> str: ...
    @overload
    async def arbeitsagentur_suggest(self, **params: Unpack[JobsArbeitsagenturSuggestDefaultParams]) -> JobsArbeitsagenturSuggestResponse: ...
    @overload
    async def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersTextResponseParams]) -> str: ...
    @overload
    async def buscadordeempleo_filters(self, **params: Unpack[JobsBuscadordeempleoFiltersDefaultParams]) -> JobsBuscadordeempleoFiltersResponse: ...
    @overload
    async def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchTextResponseParams]) -> str: ...
    @overload
    async def buscadordeempleo_search(self, **params: Unpack[JobsBuscadordeempleoSearchDefaultParams]) -> JobsBuscadordeempleoSearchResponse: ...
    @overload
    async def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyStreamParams]) -> BinaryIO: ...
    @overload
    async def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyTextResponseParams]) -> str: ...
    @overload
    async def buscadordeempleo_vacancy(self, **params: Unpack[JobsBuscadordeempleoVacancyDefaultParams]) -> JobsBuscadordeempleoVacancyResponse: ...
    @overload
    async def dpsa_circular(self, **params: Unpack[JobsDpsaCircularStreamParams]) -> BinaryIO: ...
    @overload
    async def dpsa_circular(self, **params: Unpack[JobsDpsaCircularTextResponseParams]) -> str: ...
    @overload
    async def dpsa_circular(self, **params: Unpack[JobsDpsaCircularDefaultParams]) -> JobsDpsaCircularResponse: ...
    @overload
    async def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsStreamParams]) -> BinaryIO: ...
    @overload
    async def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsTextResponseParams]) -> str: ...
    @overload
    async def dpsa_circulars(self, **params: Unpack[JobsDpsaCircularsDefaultParams]) -> JobsDpsaCircularsResponse: ...
    @overload
    async def dpsa_post(self, **params: Unpack[JobsDpsaPostStreamParams]) -> BinaryIO: ...
    @overload
    async def dpsa_post(self, **params: Unpack[JobsDpsaPostTextResponseParams]) -> str: ...
    @overload
    async def dpsa_post(self, **params: Unpack[JobsDpsaPostDefaultParams]) -> JobsDpsaPostResponse: ...
    @overload
    async def dpsa_posts(self, **params: Unpack[JobsDpsaPostsStreamParams]) -> BinaryIO: ...
    @overload
    async def dpsa_posts(self, **params: Unpack[JobsDpsaPostsTextResponseParams]) -> str: ...
    @overload
    async def dpsa_posts(self, **params: Unpack[JobsDpsaPostsDefaultParams]) -> JobsDpsaPostsResponse: ...
    @overload
    async def eures_filters(self, **params: Unpack[JobsEuresFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_filters(self, **params: Unpack[JobsEuresFiltersTextResponseParams]) -> str: ...
    @overload
    async def eures_filters(self, **params: Unpack[JobsEuresFiltersDefaultParams]) -> JobsEuresFiltersResponse: ...
    @overload
    async def eures_job(self, **params: Unpack[JobsEuresJobStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_job(self, **params: Unpack[JobsEuresJobTextResponseParams]) -> str: ...
    @overload
    async def eures_job(self, **params: Unpack[JobsEuresJobDefaultParams]) -> JobsEuresJobResponse: ...
    @overload
    async def eures_locations(self, **params: Unpack[JobsEuresLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_locations(self, **params: Unpack[JobsEuresLocationsTextResponseParams]) -> str: ...
    @overload
    async def eures_locations(self, **params: Unpack[JobsEuresLocationsDefaultParams]) -> JobsEuresLocationsResponse: ...
    @overload
    async def eures_occupations(self, **params: Unpack[JobsEuresOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_occupations(self, **params: Unpack[JobsEuresOccupationsTextResponseParams]) -> str: ...
    @overload
    async def eures_occupations(self, **params: Unpack[JobsEuresOccupationsDefaultParams]) -> JobsEuresOccupationsResponse: ...
    @overload
    async def eures_search(self, **params: Unpack[JobsEuresSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_search(self, **params: Unpack[JobsEuresSearchTextResponseParams]) -> str: ...
    @overload
    async def eures_search(self, **params: Unpack[JobsEuresSearchDefaultParams]) -> JobsEuresSearchResponse: ...
    @overload
    async def eures_skills(self, **params: Unpack[JobsEuresSkillsStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_skills(self, **params: Unpack[JobsEuresSkillsTextResponseParams]) -> str: ...
    @overload
    async def eures_skills(self, **params: Unpack[JobsEuresSkillsDefaultParams]) -> JobsEuresSkillsResponse: ...
    @overload
    async def eures_stats(self, **params: Unpack[JobsEuresStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def eures_stats(self, **params: Unpack[JobsEuresStatsTextResponseParams]) -> str: ...
    @overload
    async def eures_stats(self, **params: Unpack[JobsEuresStatsDefaultParams]) -> JobsEuresStatsResponse: ...
    @overload
    async def findajob_filters(self, **params: Unpack[JobsFindajobFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def findajob_filters(self, **params: Unpack[JobsFindajobFiltersTextResponseParams]) -> str: ...
    @overload
    async def findajob_filters(self, **params: Unpack[JobsFindajobFiltersDefaultParams]) -> JobsFindajobFiltersResponse: ...
    @overload
    async def findajob_job(self, **params: Unpack[JobsFindajobJobStreamParams]) -> BinaryIO: ...
    @overload
    async def findajob_job(self, **params: Unpack[JobsFindajobJobTextResponseParams]) -> str: ...
    @overload
    async def findajob_job(self, **params: Unpack[JobsFindajobJobDefaultParams]) -> JobsFindajobJobResponse: ...
    @overload
    async def findajob_locations(self, **params: Unpack[JobsFindajobLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def findajob_locations(self, **params: Unpack[JobsFindajobLocationsTextResponseParams]) -> str: ...
    @overload
    async def findajob_locations(self, **params: Unpack[JobsFindajobLocationsDefaultParams]) -> JobsFindajobLocationsResponse: ...
    @overload
    async def findajob_search(self, **params: Unpack[JobsFindajobSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def findajob_search(self, **params: Unpack[JobsFindajobSearchTextResponseParams]) -> str: ...
    @overload
    async def findajob_search(self, **params: Unpack[JobsFindajobSearchDefaultParams]) -> JobsFindajobSearchResponse: ...
    @overload
    async def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobTextResponseParams]) -> str: ...
    @overload
    async def google_jobs_job(self, **params: Unpack[JobsGoogleJobsJobDefaultParams]) -> JobsGoogleJobsJobResponse: ...
    @overload
    async def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchTextResponseParams]) -> str: ...
    @overload
    async def google_jobs_search(self, **params: Unpack[JobsGoogleJobsSearchDefaultParams]) -> JobsGoogleJobsSearchResponse: ...
    @overload
    async def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesStreamParams]) -> BinaryIO: ...
    @overload
    async def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesTextResponseParams]) -> str: ...
    @overload
    async def hellowork_codes(self, **params: Unpack[JobsHelloworkCodesDefaultParams]) -> JobsHelloworkCodesResponse: ...
    @overload
    async def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersTextResponseParams]) -> str: ...
    @overload
    async def hellowork_filters(self, **params: Unpack[JobsHelloworkFiltersDefaultParams]) -> JobsHelloworkFiltersResponse: ...
    @overload
    async def hellowork_job(self, **params: Unpack[JobsHelloworkJobStreamParams]) -> BinaryIO: ...
    @overload
    async def hellowork_job(self, **params: Unpack[JobsHelloworkJobTextResponseParams]) -> str: ...
    @overload
    async def hellowork_job(self, **params: Unpack[JobsHelloworkJobDefaultParams]) -> JobsHelloworkJobResponse: ...
    @overload
    async def hellowork_search(self, **params: Unpack[JobsHelloworkSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def hellowork_search(self, **params: Unpack[JobsHelloworkSearchTextResponseParams]) -> str: ...
    @overload
    async def hellowork_search(self, **params: Unpack[JobsHelloworkSearchDefaultParams]) -> JobsHelloworkSearchResponse: ...
    @overload
    async def hkies_filters(self, **params: Unpack[JobsHkiesFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def hkies_filters(self, **params: Unpack[JobsHkiesFiltersTextResponseParams]) -> str: ...
    @overload
    async def hkies_filters(self, **params: Unpack[JobsHkiesFiltersDefaultParams]) -> JobsHkiesFiltersResponse: ...
    @overload
    async def hkies_job(self, **params: Unpack[JobsHkiesJobStreamParams]) -> BinaryIO: ...
    @overload
    async def hkies_job(self, **params: Unpack[JobsHkiesJobTextResponseParams]) -> str: ...
    @overload
    async def hkies_job(self, **params: Unpack[JobsHkiesJobDefaultParams]) -> JobsHkiesJobResponse: ...
    @overload
    async def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesStreamParams]) -> BinaryIO: ...
    @overload
    async def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesTextResponseParams]) -> str: ...
    @overload
    async def hkies_job_titles(self, **params: Unpack[JobsHkiesJobTitlesDefaultParams]) -> JobsHkiesJobTitlesResponse: ...
    @overload
    async def hkies_search(self, **params: Unpack[JobsHkiesSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def hkies_search(self, **params: Unpack[JobsHkiesSearchTextResponseParams]) -> str: ...
    @overload
    async def hkies_search(self, **params: Unpack[JobsHkiesSearchDefaultParams]) -> JobsHkiesSearchResponse: ...
    @overload
    async def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersTextResponseParams]) -> str: ...
    @overload
    async def ibm_jobs_filters(self, **params: Unpack[JobsIbmJobsFiltersDefaultParams]) -> JobsIbmJobsFiltersResponse: ...
    @overload
    async def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobTextResponseParams]) -> str: ...
    @overload
    async def ibm_jobs_job(self, **params: Unpack[JobsIbmJobsJobDefaultParams]) -> JobsIbmJobsJobResponse: ...
    @overload
    async def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchTextResponseParams]) -> str: ...
    @overload
    async def ibm_jobs_search(self, **params: Unpack[JobsIbmJobsSearchDefaultParams]) -> JobsIbmJobsSearchResponse: ...
    @overload
    async def indeed_countries(self, **params: Unpack[JobsIndeedCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def indeed_countries(self, **params: Unpack[JobsIndeedCountriesTextResponseParams]) -> str: ...
    @overload
    async def indeed_countries(self, **params: Unpack[JobsIndeedCountriesDefaultParams]) -> JobsIndeedCountriesResponse: ...
    @overload
    async def indeed_job(self, **params: Unpack[JobsIndeedJobStreamParams]) -> BinaryIO: ...
    @overload
    async def indeed_job(self, **params: Unpack[JobsIndeedJobTextResponseParams]) -> str: ...
    @overload
    async def indeed_job(self, **params: Unpack[JobsIndeedJobDefaultParams]) -> JobsIndeedJobResponse: ...
    @overload
    async def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestTextResponseParams]) -> str: ...
    @overload
    async def indeed_locations_suggest(self, **params: Unpack[JobsIndeedLocationsSuggestDefaultParams]) -> JobsIndeedLocationsSuggestResponse: ...
    @overload
    async def indeed_search(self, **params: Unpack[JobsIndeedSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def indeed_search(self, **params: Unpack[JobsIndeedSearchTextResponseParams]) -> str: ...
    @overload
    async def indeed_search(self, **params: Unpack[JobsIndeedSearchDefaultParams]) -> JobsIndeedSearchResponse: ...
    @overload
    async def iskur_districts(self, **params: Unpack[JobsIskurDistrictsStreamParams]) -> BinaryIO: ...
    @overload
    async def iskur_districts(self, **params: Unpack[JobsIskurDistrictsTextResponseParams]) -> str: ...
    @overload
    async def iskur_districts(self, **params: Unpack[JobsIskurDistrictsDefaultParams]) -> JobsIskurDistrictsResponse: ...
    @overload
    async def iskur_filters(self, **params: Unpack[JobsIskurFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def iskur_filters(self, **params: Unpack[JobsIskurFiltersTextResponseParams]) -> str: ...
    @overload
    async def iskur_filters(self, **params: Unpack[JobsIskurFiltersDefaultParams]) -> JobsIskurFiltersResponse: ...
    @overload
    async def iskur_job(self, **params: Unpack[JobsIskurJobStreamParams]) -> BinaryIO: ...
    @overload
    async def iskur_job(self, **params: Unpack[JobsIskurJobTextResponseParams]) -> str: ...
    @overload
    async def iskur_job(self, **params: Unpack[JobsIskurJobDefaultParams]) -> JobsIskurJobResponse: ...
    @overload
    async def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    async def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsTextResponseParams]) -> str: ...
    @overload
    async def iskur_occupations(self, **params: Unpack[JobsIskurOccupationsDefaultParams]) -> JobsIskurOccupationsResponse: ...
    @overload
    async def iskur_search(self, **params: Unpack[JobsIskurSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def iskur_search(self, **params: Unpack[JobsIskurSearchTextResponseParams]) -> str: ...
    @overload
    async def iskur_search(self, **params: Unpack[JobsIskurSearchDefaultParams]) -> JobsIskurSearchResponse: ...
    @overload
    async def jobbank_job(self, **params: Unpack[JobsJobbankJobStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_job(self, **params: Unpack[JobsJobbankJobTextResponseParams]) -> str: ...
    @overload
    async def jobbank_job(self, **params: Unpack[JobsJobbankJobDefaultParams]) -> JobsJobbankJobResponse: ...
    @overload
    async def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestTextResponseParams]) -> str: ...
    @overload
    async def jobbank_job_titles_suggest(self, **params: Unpack[JobsJobbankJobTitlesSuggestDefaultParams]) -> JobsJobbankJobTitlesSuggestResponse: ...
    @overload
    async def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyTextResponseParams]) -> str: ...
    @overload
    async def jobbank_job_how_to_apply(self, **params: Unpack[JobsJobbankJobHowToApplyDefaultParams]) -> JobsJobbankJobHowToApplyResponse: ...
    @overload
    async def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestTextResponseParams]) -> str: ...
    @overload
    async def jobbank_locations_suggest(self, **params: Unpack[JobsJobbankLocationsSuggestDefaultParams]) -> JobsJobbankLocationsSuggestResponse: ...
    @overload
    async def jobbank_search(self, **params: Unpack[JobsJobbankSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_search(self, **params: Unpack[JobsJobbankSearchTextResponseParams]) -> str: ...
    @overload
    async def jobbank_search(self, **params: Unpack[JobsJobbankSearchDefaultParams]) -> JobsJobbankSearchResponse: ...
    @overload
    async def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsStreamParams]) -> BinaryIO: ...
    @overload
    async def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsTextResponseParams]) -> str: ...
    @overload
    async def jobbank_search_facets(self, **params: Unpack[JobsJobbankSearchFacetsDefaultParams]) -> JobsJobbankSearchFacetsResponse: ...
    @overload
    async def jobroom_job(self, **params: Unpack[JobsJobroomJobStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_job(self, **params: Unpack[JobsJobroomJobTextResponseParams]) -> str: ...
    @overload
    async def jobroom_job(self, **params: Unpack[JobsJobroomJobDefaultParams]) -> JobsJobroomJobResponse: ...
    @overload
    async def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestTextResponseParams]) -> str: ...
    @overload
    async def jobroom_localities_suggest(self, **params: Unpack[JobsJobroomLocalitiesSuggestDefaultParams]) -> JobsJobroomLocalitiesSuggestResponse: ...
    @overload
    async def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsTextResponseParams]) -> str: ...
    @overload
    async def jobroom_occupation_labels(self, **params: Unpack[JobsJobroomOccupationLabelsDefaultParams]) -> JobsJobroomOccupationLabelsResponse: ...
    @overload
    async def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestTextResponseParams]) -> str: ...
    @overload
    async def jobroom_occupations_suggest(self, **params: Unpack[JobsJobroomOccupationsSuggestDefaultParams]) -> JobsJobroomOccupationsSuggestResponse: ...
    @overload
    async def jobroom_search(self, **params: Unpack[JobsJobroomSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_search(self, **params: Unpack[JobsJobroomSearchTextResponseParams]) -> str: ...
    @overload
    async def jobroom_search(self, **params: Unpack[JobsJobroomSearchDefaultParams]) -> JobsJobroomSearchResponse: ...
    @overload
    async def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersTextResponseParams]) -> str: ...
    @overload
    async def jobroom_search_filters(self, **params: Unpack[JobsJobroomSearchFiltersDefaultParams]) -> JobsJobroomSearchFiltersResponse: ...
    @overload
    async def ashby_board(self, **params: Unpack[JobsAshbyBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def ashby_board(self, **params: Unpack[JobsAshbyBoardTextResponseParams]) -> str: ...
    @overload
    async def ashby_board(self, **params: Unpack[JobsAshbyBoardDefaultParams]) -> JobsAshbyBoardResponse: ...
    @overload
    async def company_search(self, **params: Unpack[JobsCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def company_search(self, **params: Unpack[JobsCompanySearchTextResponseParams]) -> str: ...
    @overload
    async def company_search(self, **params: Unpack[JobsCompanySearchDefaultParams]) -> JobsCompanySearchResponse: ...
    @overload
    async def eightfold_board(self, **params: Unpack[JobsEightfoldBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def eightfold_board(self, **params: Unpack[JobsEightfoldBoardTextResponseParams]) -> str: ...
    @overload
    async def eightfold_board(self, **params: Unpack[JobsEightfoldBoardDefaultParams]) -> JobsEightfoldBoardResponse: ...
    @overload
    async def eightfold_job(self, **params: Unpack[JobsEightfoldJobStreamParams]) -> BinaryIO: ...
    @overload
    async def eightfold_job(self, **params: Unpack[JobsEightfoldJobTextResponseParams]) -> str: ...
    @overload
    async def eightfold_job(self, **params: Unpack[JobsEightfoldJobDefaultParams]) -> JobsEightfoldJobResponse: ...
    @overload
    async def gem_board(self, **params: Unpack[JobsGemBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def gem_board(self, **params: Unpack[JobsGemBoardTextResponseParams]) -> str: ...
    @overload
    async def gem_board(self, **params: Unpack[JobsGemBoardDefaultParams]) -> JobsGemBoardResponse: ...
    @overload
    async def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardTextResponseParams]) -> str: ...
    @overload
    async def greenhouse_board(self, **params: Unpack[JobsGreenhouseBoardDefaultParams]) -> JobsGreenhouseBoardResponse: ...
    @overload
    async def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobStreamParams]) -> BinaryIO: ...
    @overload
    async def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobTextResponseParams]) -> str: ...
    @overload
    async def greenhouse_job(self, **params: Unpack[JobsGreenhouseJobDefaultParams]) -> JobsGreenhouseJobResponse: ...
    @overload
    async def gupy_board(self, **params: Unpack[JobsGupyBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def gupy_board(self, **params: Unpack[JobsGupyBoardTextResponseParams]) -> str: ...
    @overload
    async def gupy_board(self, **params: Unpack[JobsGupyBoardDefaultParams]) -> JobsGupyBoardResponse: ...
    @overload
    async def gupy_job(self, **params: Unpack[JobsGupyJobStreamParams]) -> BinaryIO: ...
    @overload
    async def gupy_job(self, **params: Unpack[JobsGupyJobTextResponseParams]) -> str: ...
    @overload
    async def gupy_job(self, **params: Unpack[JobsGupyJobDefaultParams]) -> JobsGupyJobResponse: ...
    @overload
    async def hiring_signals(self, **params: Unpack[JobsHiringSignalsStreamParams]) -> BinaryIO: ...
    @overload
    async def hiring_signals(self, **params: Unpack[JobsHiringSignalsTextResponseParams]) -> str: ...
    @overload
    async def hiring_signals(self, **params: Unpack[JobsHiringSignalsDefaultParams]) -> JobsHiringSignalsResponse: ...
    @overload
    async def icims_board(self, **params: Unpack[JobsIcimsBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def icims_board(self, **params: Unpack[JobsIcimsBoardTextResponseParams]) -> str: ...
    @overload
    async def icims_board(self, **params: Unpack[JobsIcimsBoardDefaultParams]) -> JobsIcimsBoardResponse: ...
    @overload
    async def icims_job(self, **params: Unpack[JobsIcimsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def icims_job(self, **params: Unpack[JobsIcimsJobTextResponseParams]) -> str: ...
    @overload
    async def icims_job(self, **params: Unpack[JobsIcimsJobDefaultParams]) -> JobsIcimsJobResponse: ...
    @overload
    async def lever_posting(self, **params: Unpack[JobsLeverPostingStreamParams]) -> BinaryIO: ...
    @overload
    async def lever_posting(self, **params: Unpack[JobsLeverPostingTextResponseParams]) -> str: ...
    @overload
    async def lever_posting(self, **params: Unpack[JobsLeverPostingDefaultParams]) -> JobsLeverPostingResponse: ...
    @overload
    async def lever_postings(self, **params: Unpack[JobsLeverPostingsStreamParams]) -> BinaryIO: ...
    @overload
    async def lever_postings(self, **params: Unpack[JobsLeverPostingsTextResponseParams]) -> str: ...
    @overload
    async def lever_postings(self, **params: Unpack[JobsLeverPostingsDefaultParams]) -> JobsLeverPostingsResponse: ...
    @overload
    async def oracle_board(self, **params: Unpack[JobsOracleBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def oracle_board(self, **params: Unpack[JobsOracleBoardTextResponseParams]) -> str: ...
    @overload
    async def oracle_board(self, **params: Unpack[JobsOracleBoardDefaultParams]) -> JobsOracleBoardResponse: ...
    @overload
    async def oracle_job(self, **params: Unpack[JobsOracleJobStreamParams]) -> BinaryIO: ...
    @overload
    async def oracle_job(self, **params: Unpack[JobsOracleJobTextResponseParams]) -> str: ...
    @overload
    async def oracle_job(self, **params: Unpack[JobsOracleJobDefaultParams]) -> JobsOracleJobResponse: ...
    @overload
    async def personio_feed(self, **params: Unpack[JobsPersonioFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def personio_feed(self, **params: Unpack[JobsPersonioFeedTextResponseParams]) -> str: ...
    @overload
    async def personio_feed(self, **params: Unpack[JobsPersonioFeedDefaultParams]) -> JobsPersonioFeedResponse: ...
    @overload
    async def phenom_board(self, **params: Unpack[JobsPhenomBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def phenom_board(self, **params: Unpack[JobsPhenomBoardTextResponseParams]) -> str: ...
    @overload
    async def phenom_board(self, **params: Unpack[JobsPhenomBoardDefaultParams]) -> JobsPhenomBoardResponse: ...
    @overload
    async def phenom_job(self, **params: Unpack[JobsPhenomJobStreamParams]) -> BinaryIO: ...
    @overload
    async def phenom_job(self, **params: Unpack[JobsPhenomJobTextResponseParams]) -> str: ...
    @overload
    async def phenom_job(self, **params: Unpack[JobsPhenomJobDefaultParams]) -> JobsPhenomJobResponse: ...
    @overload
    async def pinpoint_board(self, **params: Unpack[JobsPinpointBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def pinpoint_board(self, **params: Unpack[JobsPinpointBoardTextResponseParams]) -> str: ...
    @overload
    async def pinpoint_board(self, **params: Unpack[JobsPinpointBoardDefaultParams]) -> JobsPinpointBoardResponse: ...
    @overload
    async def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferStreamParams]) -> BinaryIO: ...
    @overload
    async def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferTextResponseParams]) -> str: ...
    @overload
    async def recruitee_offer(self, **params: Unpack[JobsRecruiteeOfferDefaultParams]) -> JobsRecruiteeOfferResponse: ...
    @overload
    async def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersStreamParams]) -> BinaryIO: ...
    @overload
    async def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersTextResponseParams]) -> str: ...
    @overload
    async def recruitee_offers(self, **params: Unpack[JobsRecruiteeOffersDefaultParams]) -> JobsRecruiteeOffersResponse: ...
    @overload
    async def rippling_board(self, **params: Unpack[JobsRipplingBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def rippling_board(self, **params: Unpack[JobsRipplingBoardTextResponseParams]) -> str: ...
    @overload
    async def rippling_board(self, **params: Unpack[JobsRipplingBoardDefaultParams]) -> JobsRipplingBoardResponse: ...
    @overload
    async def rippling_job(self, **params: Unpack[JobsRipplingJobStreamParams]) -> BinaryIO: ...
    @overload
    async def rippling_job(self, **params: Unpack[JobsRipplingJobTextResponseParams]) -> str: ...
    @overload
    async def rippling_job(self, **params: Unpack[JobsRipplingJobDefaultParams]) -> JobsRipplingJobResponse: ...
    @overload
    async def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingStreamParams]) -> BinaryIO: ...
    @overload
    async def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingTextResponseParams]) -> str: ...
    @overload
    async def smartrecruiters_posting(self, **params: Unpack[JobsSmartrecruitersPostingDefaultParams]) -> JobsSmartrecruitersPostingResponse: ...
    @overload
    async def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsStreamParams]) -> BinaryIO: ...
    @overload
    async def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsTextResponseParams]) -> str: ...
    @overload
    async def smartrecruiters_postings(self, **params: Unpack[JobsSmartrecruitersPostingsDefaultParams]) -> JobsSmartrecruitersPostingsResponse: ...
    @overload
    async def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsStreamParams]) -> BinaryIO: ...
    @overload
    async def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsTextResponseParams]) -> str: ...
    @overload
    async def teamtailor_jobs(self, **params: Unpack[JobsTeamtailorJobsDefaultParams]) -> JobsTeamtailorJobsResponse: ...
    @overload
    async def ukg_board(self, **params: Unpack[JobsUkgBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def ukg_board(self, **params: Unpack[JobsUkgBoardTextResponseParams]) -> str: ...
    @overload
    async def ukg_board(self, **params: Unpack[JobsUkgBoardDefaultParams]) -> JobsUkgBoardResponse: ...
    @overload
    async def workable_posting(self, **params: Unpack[JobsWorkablePostingStreamParams]) -> BinaryIO: ...
    @overload
    async def workable_posting(self, **params: Unpack[JobsWorkablePostingTextResponseParams]) -> str: ...
    @overload
    async def workable_posting(self, **params: Unpack[JobsWorkablePostingDefaultParams]) -> JobsWorkablePostingResponse: ...
    @overload
    async def workable_postings(self, **params: Unpack[JobsWorkablePostingsStreamParams]) -> BinaryIO: ...
    @overload
    async def workable_postings(self, **params: Unpack[JobsWorkablePostingsTextResponseParams]) -> str: ...
    @overload
    async def workable_postings(self, **params: Unpack[JobsWorkablePostingsDefaultParams]) -> JobsWorkablePostingsResponse: ...
    @overload
    async def workday_board(self, **params: Unpack[JobsWorkdayBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def workday_board(self, **params: Unpack[JobsWorkdayBoardTextResponseParams]) -> str: ...
    @overload
    async def workday_board(self, **params: Unpack[JobsWorkdayBoardDefaultParams]) -> JobsWorkdayBoardResponse: ...
    @overload
    async def workday_job(self, **params: Unpack[JobsWorkdayJobStreamParams]) -> BinaryIO: ...
    @overload
    async def workday_job(self, **params: Unpack[JobsWorkdayJobTextResponseParams]) -> str: ...
    @overload
    async def workday_job(self, **params: Unpack[JobsWorkdayJobDefaultParams]) -> JobsWorkdayJobResponse: ...
    @overload
    async def jobtech_ad(self, **params: Unpack[JobsJobtechAdStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_ad(self, **params: Unpack[JobsJobtechAdTextResponseParams]) -> str: ...
    @overload
    async def jobtech_ad(self, **params: Unpack[JobsJobtechAdDefaultParams]) -> JobsJobtechAdResponse: ...
    @overload
    async def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteTextResponseParams]) -> str: ...
    @overload
    async def jobtech_complete(self, **params: Unpack[JobsJobtechCompleteDefaultParams]) -> JobsJobtechCompleteResponse: ...
    @overload
    async def jobtech_search(self, **params: Unpack[JobsJobtechSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_search(self, **params: Unpack[JobsJobtechSearchTextResponseParams]) -> str: ...
    @overload
    async def jobtech_search(self, **params: Unpack[JobsJobtechSearchDefaultParams]) -> JobsJobtechSearchResponse: ...
    @overload
    async def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def jobtech_taxonomy_autocomplete(self, **params: Unpack[JobsJobtechTaxonomyAutocompleteDefaultParams]) -> JobsJobtechTaxonomyAutocompleteResponse: ...
    @overload
    async def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsTextResponseParams]) -> str: ...
    @overload
    async def jobtech_taxonomy_concepts(self, **params: Unpack[JobsJobtechTaxonomyConceptsDefaultParams]) -> JobsJobtechTaxonomyConceptsResponse: ...
    @overload
    async def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesTextResponseParams]) -> str: ...
    @overload
    async def jobtech_taxonomy_types(self, **params: Unpack[JobsJobtechTaxonomyTypesDefaultParams]) -> JobsJobtechTaxonomyTypesResponse: ...
    @overload
    async def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsStreamParams]) -> BinaryIO: ...
    @overload
    async def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsTextResponseParams]) -> str: ...
    @overload
    async def jobtech_taxonomy_versions(self, **params: Unpack[JobsJobtechTaxonomyVersionsDefaultParams]) -> JobsJobtechTaxonomyVersionsResponse: ...
    @overload
    async def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesStreamParams]) -> BinaryIO: ...
    @overload
    async def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesTextResponseParams]) -> str: ...
    @overload
    async def karirhub_codes(self, **params: Unpack[JobsKarirhubCodesDefaultParams]) -> JobsKarirhubCodesResponse: ...
    @overload
    async def karirhub_search(self, **params: Unpack[JobsKarirhubSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def karirhub_search(self, **params: Unpack[JobsKarirhubSearchTextResponseParams]) -> str: ...
    @overload
    async def karirhub_search(self, **params: Unpack[JobsKarirhubSearchDefaultParams]) -> JobsKarirhubSearchResponse: ...
    @overload
    async def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsStreamParams]) -> BinaryIO: ...
    @overload
    async def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsTextResponseParams]) -> str: ...
    @overload
    async def karirhub_skills(self, **params: Unpack[JobsKarirhubSkillsDefaultParams]) -> JobsKarirhubSkillsResponse: ...
    @overload
    async def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyStreamParams]) -> BinaryIO: ...
    @overload
    async def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyTextResponseParams]) -> str: ...
    @overload
    async def karirhub_vacancy(self, **params: Unpack[JobsKarirhubVacancyDefaultParams]) -> JobsKarirhubVacancyResponse: ...
    @overload
    async def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobTextResponseParams]) -> str: ...
    @overload
    async def meta_jobs_job(self, **params: Unpack[JobsMetaJobsJobDefaultParams]) -> JobsMetaJobsJobResponse: ...
    @overload
    async def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListStreamParams]) -> BinaryIO: ...
    @overload
    async def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListTextResponseParams]) -> str: ...
    @overload
    async def meta_jobs_list(self, **params: Unpack[JobsMetaJobsListDefaultParams]) -> JobsMetaJobsListResponse: ...
    @overload
    async def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchTextResponseParams]) -> str: ...
    @overload
    async def meta_jobs_search(self, **params: Unpack[JobsMetaJobsSearchDefaultParams]) -> JobsMetaJobsSearchResponse: ...
    @overload
    async def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsTextResponseParams]) -> str: ...
    @overload
    async def mpsv_codelists(self, **params: Unpack[JobsMpsvCodelistsDefaultParams]) -> JobsMpsvCodelistsResponse: ...
    @overload
    async def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsTextResponseParams]) -> str: ...
    @overload
    async def mpsv_districts(self, **params: Unpack[JobsMpsvDistrictsDefaultParams]) -> JobsMpsvDistrictsResponse: ...
    @overload
    async def mpsv_job(self, **params: Unpack[JobsMpsvJobStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_job(self, **params: Unpack[JobsMpsvJobTextResponseParams]) -> str: ...
    @overload
    async def mpsv_job(self, **params: Unpack[JobsMpsvJobDefaultParams]) -> JobsMpsvJobResponse: ...
    @overload
    async def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesTextResponseParams]) -> str: ...
    @overload
    async def mpsv_municipalities(self, **params: Unpack[JobsMpsvMunicipalitiesDefaultParams]) -> JobsMpsvMunicipalitiesResponse: ...
    @overload
    async def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsTextResponseParams]) -> str: ...
    @overload
    async def mpsv_regions(self, **params: Unpack[JobsMpsvRegionsDefaultParams]) -> JobsMpsvRegionsResponse: ...
    @overload
    async def mpsv_search(self, **params: Unpack[JobsMpsvSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def mpsv_search(self, **params: Unpack[JobsMpsvSearchTextResponseParams]) -> str: ...
    @overload
    async def mpsv_search(self, **params: Unpack[JobsMpsvSearchDefaultParams]) -> JobsMpsvSearchResponse: ...
    @overload
    async def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_companies_search(self, **params: Unpack[JobsMycareersfutureCompaniesSearchDefaultParams]) -> JobsMycareersfutureCompaniesSearchResponse: ...
    @overload
    async def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_company(self, **params: Unpack[JobsMycareersfutureCompanyDefaultParams]) -> JobsMycareersfutureCompanyResponse: ...
    @overload
    async def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_company_jobs(self, **params: Unpack[JobsMycareersfutureCompanyJobsDefaultParams]) -> JobsMycareersfutureCompanyJobsResponse: ...
    @overload
    async def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_job(self, **params: Unpack[JobsMycareersfutureJobDefaultParams]) -> JobsMycareersfutureJobResponse: ...
    @overload
    async def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_job_titles_suggest(self, **params: Unpack[JobsMycareersfutureJobTitlesSuggestDefaultParams]) -> JobsMycareersfutureJobTitlesSuggestResponse: ...
    @overload
    async def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_search(self, **params: Unpack[JobsMycareersfutureSearchDefaultParams]) -> JobsMycareersfutureSearchResponse: ...
    @overload
    async def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_search_filters(self, **params: Unpack[JobsMycareersfutureSearchFiltersDefaultParams]) -> JobsMycareersfutureSearchFiltersResponse: ...
    @overload
    async def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestTextResponseParams]) -> str: ...
    @overload
    async def mycareersfuture_skills_suggest(self, **params: Unpack[JobsMycareersfutureSkillsSuggestDefaultParams]) -> JobsMycareersfutureSkillsSuggestResponse: ...
    @overload
    async def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersTextResponseParams]) -> str: ...
    @overload
    async def mymsd_filters(self, **params: Unpack[JobsMymsdFiltersDefaultParams]) -> JobsMymsdFiltersResponse: ...
    @overload
    async def mymsd_job(self, **params: Unpack[JobsMymsdJobStreamParams]) -> BinaryIO: ...
    @overload
    async def mymsd_job(self, **params: Unpack[JobsMymsdJobTextResponseParams]) -> str: ...
    @overload
    async def mymsd_job(self, **params: Unpack[JobsMymsdJobDefaultParams]) -> JobsMymsdJobResponse: ...
    @overload
    async def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsTextResponseParams]) -> str: ...
    @overload
    async def mymsd_locations(self, **params: Unpack[JobsMymsdLocationsDefaultParams]) -> JobsMymsdLocationsResponse: ...
    @overload
    async def mymsd_search(self, **params: Unpack[JobsMymsdSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def mymsd_search(self, **params: Unpack[JobsMymsdSearchTextResponseParams]) -> str: ...
    @overload
    async def mymsd_search(self, **params: Unpack[JobsMymsdSearchDefaultParams]) -> JobsMymsdSearchResponse: ...
    @overload
    async def ncs_filters(self, **params: Unpack[JobsNcsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_filters(self, **params: Unpack[JobsNcsFiltersTextResponseParams]) -> str: ...
    @overload
    async def ncs_filters(self, **params: Unpack[JobsNcsFiltersDefaultParams]) -> JobsNcsFiltersResponse: ...
    @overload
    async def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasTextResponseParams]) -> str: ...
    @overload
    async def ncs_functional_areas(self, **params: Unpack[JobsNcsFunctionalAreasDefaultParams]) -> JobsNcsFunctionalAreasResponse: ...
    @overload
    async def ncs_international(self, **params: Unpack[JobsNcsInternationalStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_international(self, **params: Unpack[JobsNcsInternationalTextResponseParams]) -> str: ...
    @overload
    async def ncs_international(self, **params: Unpack[JobsNcsInternationalDefaultParams]) -> JobsNcsInternationalResponse: ...
    @overload
    async def ncs_job(self, **params: Unpack[JobsNcsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_job(self, **params: Unpack[JobsNcsJobTextResponseParams]) -> str: ...
    @overload
    async def ncs_job(self, **params: Unpack[JobsNcsJobDefaultParams]) -> JobsNcsJobResponse: ...
    @overload
    async def ncs_search(self, **params: Unpack[JobsNcsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_search(self, **params: Unpack[JobsNcsSearchTextResponseParams]) -> str: ...
    @overload
    async def ncs_search(self, **params: Unpack[JobsNcsSearchDefaultParams]) -> JobsNcsSearchResponse: ...
    @overload
    async def ncs_suggest(self, **params: Unpack[JobsNcsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def ncs_suggest(self, **params: Unpack[JobsNcsSuggestTextResponseParams]) -> str: ...
    @overload
    async def ncs_suggest(self, **params: Unpack[JobsNcsSuggestDefaultParams]) -> JobsNcsSuggestResponse: ...
    @overload
    async def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersTextResponseParams]) -> str: ...
    @overload
    async def neaims_filters(self, **params: Unpack[JobsNeaimsFiltersDefaultParams]) -> JobsNeaimsFiltersResponse: ...
    @overload
    async def neaims_job(self, **params: Unpack[JobsNeaimsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def neaims_job(self, **params: Unpack[JobsNeaimsJobTextResponseParams]) -> str: ...
    @overload
    async def neaims_job(self, **params: Unpack[JobsNeaimsJobDefaultParams]) -> JobsNeaimsJobResponse: ...
    @overload
    async def neaims_search(self, **params: Unpack[JobsNeaimsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def neaims_search(self, **params: Unpack[JobsNeaimsSearchTextResponseParams]) -> str: ...
    @overload
    async def neaims_search(self, **params: Unpack[JobsNeaimsSearchDefaultParams]) -> JobsNeaimsSearchResponse: ...
    @overload
    async def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarTextResponseParams]) -> str: ...
    @overload
    async def neaims_similar(self, **params: Unpack[JobsNeaimsSimilarDefaultParams]) -> JobsNeaimsSimilarResponse: ...
    @overload
    async def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesStreamParams]) -> BinaryIO: ...
    @overload
    async def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesTextResponseParams]) -> str: ...
    @overload
    async def taiwanjobs_codes(self, **params: Unpack[JobsTaiwanjobsCodesDefaultParams]) -> JobsTaiwanjobsCodesResponse: ...
    @overload
    async def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersTextResponseParams]) -> str: ...
    @overload
    async def taiwanjobs_filters(self, **params: Unpack[JobsTaiwanjobsFiltersDefaultParams]) -> JobsTaiwanjobsFiltersResponse: ...
    @overload
    async def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobTextResponseParams]) -> str: ...
    @overload
    async def taiwanjobs_job(self, **params: Unpack[JobsTaiwanjobsJobDefaultParams]) -> JobsTaiwanjobsJobResponse: ...
    @overload
    async def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchTextResponseParams]) -> str: ...
    @overload
    async def taiwanjobs_search(self, **params: Unpack[JobsTaiwanjobsSearchDefaultParams]) -> JobsTaiwanjobsSearchResponse: ...
    @overload
    async def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobTextResponseParams]) -> str: ...
    @overload
    async def tesla_jobs_job(self, **params: Unpack[JobsTeslaJobsJobDefaultParams]) -> JobsTeslaJobsJobResponse: ...
    @overload
    async def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListStreamParams]) -> BinaryIO: ...
    @overload
    async def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListTextResponseParams]) -> str: ...
    @overload
    async def tesla_jobs_list(self, **params: Unpack[JobsTeslaJobsListDefaultParams]) -> JobsTeslaJobsListResponse: ...
    @overload
    async def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesStreamParams]) -> BinaryIO: ...
    @overload
    async def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesTextResponseParams]) -> str: ...
    @overload
    async def tyomarkkinatori_codes(self, **params: Unpack[JobsTyomarkkinatoriCodesDefaultParams]) -> JobsTyomarkkinatoriCodesResponse: ...
    @overload
    async def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobStreamParams]) -> BinaryIO: ...
    @overload
    async def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobTextResponseParams]) -> str: ...
    @overload
    async def tyomarkkinatori_job(self, **params: Unpack[JobsTyomarkkinatoriJobDefaultParams]) -> JobsTyomarkkinatoriJobResponse: ...
    @overload
    async def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    async def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsTextResponseParams]) -> str: ...
    @overload
    async def tyomarkkinatori_occupations(self, **params: Unpack[JobsTyomarkkinatoriOccupationsDefaultParams]) -> JobsTyomarkkinatoriOccupationsResponse: ...
    @overload
    async def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchTextResponseParams]) -> str: ...
    @overload
    async def tyomarkkinatori_search(self, **params: Unpack[JobsTyomarkkinatoriSearchDefaultParams]) -> JobsTyomarkkinatoriSearchResponse: ...
    @overload
    async def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersTextResponseParams]) -> str: ...
    @overload
    async def usajobs_filters(self, **params: Unpack[JobsUsajobsFiltersDefaultParams]) -> JobsUsajobsFiltersResponse: ...
    @overload
    async def usajobs_job(self, **params: Unpack[JobsUsajobsJobStreamParams]) -> BinaryIO: ...
    @overload
    async def usajobs_job(self, **params: Unpack[JobsUsajobsJobTextResponseParams]) -> str: ...
    @overload
    async def usajobs_job(self, **params: Unpack[JobsUsajobsJobDefaultParams]) -> JobsUsajobsJobResponse: ...
    @overload
    async def usajobs_search(self, **params: Unpack[JobsUsajobsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def usajobs_search(self, **params: Unpack[JobsUsajobsSearchTextResponseParams]) -> str: ...
    @overload
    async def usajobs_search(self, **params: Unpack[JobsUsajobsSearchDefaultParams]) -> JobsUsajobsSearchResponse: ...
    @overload
    async def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestTextResponseParams]) -> str: ...
    @overload
    async def usajobs_suggest(self, **params: Unpack[JobsUsajobsSuggestDefaultParams]) -> JobsUsajobsSuggestResponse: ...
    @overload
    async def work24_codes(self, **params: Unpack[JobsWork24CodesStreamParams]) -> BinaryIO: ...
    @overload
    async def work24_codes(self, **params: Unpack[JobsWork24CodesTextResponseParams]) -> str: ...
    @overload
    async def work24_codes(self, **params: Unpack[JobsWork24CodesDefaultParams]) -> JobsWork24CodesResponse: ...
    @overload
    async def work24_filters(self, **params: Unpack[JobsWork24FiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def work24_filters(self, **params: Unpack[JobsWork24FiltersTextResponseParams]) -> str: ...
    @overload
    async def work24_filters(self, **params: Unpack[JobsWork24FiltersDefaultParams]) -> JobsWork24FiltersResponse: ...
    @overload
    async def work24_job(self, **params: Unpack[JobsWork24JobStreamParams]) -> BinaryIO: ...
    @overload
    async def work24_job(self, **params: Unpack[JobsWork24JobTextResponseParams]) -> str: ...
    @overload
    async def work24_job(self, **params: Unpack[JobsWork24JobDefaultParams]) -> JobsWork24JobResponse: ...
    @overload
    async def work24_search(self, **params: Unpack[JobsWork24SearchStreamParams]) -> BinaryIO: ...
    @overload
    async def work24_search(self, **params: Unpack[JobsWork24SearchTextResponseParams]) -> str: ...
    @overload
    async def work24_search(self, **params: Unpack[JobsWork24SearchDefaultParams]) -> JobsWork24SearchResponse: ...
    @overload
    async def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_filters(self, **params: Unpack[JobsWorkforceaustraliaFiltersDefaultParams]) -> JobsWorkforceaustraliaFiltersResponse: ...
    @overload
    async def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_in_demand(self, **params: Unpack[JobsWorkforceaustraliaInDemandDefaultParams]) -> JobsWorkforceaustraliaInDemandResponse: ...
    @overload
    async def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_job(self, **params: Unpack[JobsWorkforceaustraliaJobDefaultParams]) -> JobsWorkforceaustraliaJobResponse: ...
    @overload
    async def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_occupations(self, **params: Unpack[JobsWorkforceaustraliaOccupationsDefaultParams]) -> JobsWorkforceaustraliaOccupationsResponse: ...
    @overload
    async def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_search(self, **params: Unpack[JobsWorkforceaustraliaSearchDefaultParams]) -> JobsWorkforceaustraliaSearchResponse: ...
    @overload
    async def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestTextResponseParams]) -> str: ...
    @overload
    async def workforceaustralia_suggest(self, **params: Unpack[JobsWorkforceaustraliaSuggestDefaultParams]) -> JobsWorkforceaustraliaSuggestResponse: ...

JobsAmazonJobsCategoriesDefaultParams = TypedDict('JobsAmazonJobsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsAmazonJobsCategoriesTextResponseParams = TypedDict('JobsAmazonJobsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsAmazonJobsCategoriesStreamParams = TypedDict('JobsAmazonJobsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsAmazonJobsJobDefaultParams = TypedDict('JobsAmazonJobsJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsAmazonJobsJobTextResponseParams = TypedDict('JobsAmazonJobsJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsAmazonJobsJobStreamParams = TypedDict('JobsAmazonJobsJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsAmazonJobsSearchDefaultParams = TypedDict('JobsAmazonJobsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['administrative-support', 'applied-science', 'audio-video-photography-production', 'business-intelligence', 'business-merchant-development', 'buying-planning-instock-management', 'corporate-operations', 'customer-service', 'data-science', 'database-administration', 'design', 'economics', 'editorial-writing-content-management', 'facilities-maintenance-real-estate', 'finance-accounting', 'fulfillment-associate', 'fulfillment-operations-management', 'fulfillment-warehouse-associate', 'hardware-development', 'human-resources', 'investigation-loss-prevention', 'leadership-development-training', 'legal', 'machine-learning-science', 'marketing-pr', 'medical-health-safety', 'operations-it-support-engineering', 'procurement', 'project-program-product-management-non-tech', 'project-program-product-management-technical', 'public-policy', 'public-relations', 'research-science', 'sales-advertising-account-management', 'software-development', 'solutions-architect', 'supply-chain-transportation-management', 'systems-quality-security-engineering']],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['relevant', 'recent']],
}, total=False)

JobsAmazonJobsSearchTextResponseParams = TypedDict('JobsAmazonJobsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['administrative-support', 'applied-science', 'audio-video-photography-production', 'business-intelligence', 'business-merchant-development', 'buying-planning-instock-management', 'corporate-operations', 'customer-service', 'data-science', 'database-administration', 'design', 'economics', 'editorial-writing-content-management', 'facilities-maintenance-real-estate', 'finance-accounting', 'fulfillment-associate', 'fulfillment-operations-management', 'fulfillment-warehouse-associate', 'hardware-development', 'human-resources', 'investigation-loss-prevention', 'leadership-development-training', 'legal', 'machine-learning-science', 'marketing-pr', 'medical-health-safety', 'operations-it-support-engineering', 'procurement', 'project-program-product-management-non-tech', 'project-program-product-management-technical', 'public-policy', 'public-relations', 'research-science', 'sales-advertising-account-management', 'software-development', 'solutions-architect', 'supply-chain-transportation-management', 'systems-quality-security-engineering']],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['relevant', 'recent']],
}, total=False)

JobsAmazonJobsSearchStreamParams = TypedDict('JobsAmazonJobsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'category': NotRequired[Literal['administrative-support', 'applied-science', 'audio-video-photography-production', 'business-intelligence', 'business-merchant-development', 'buying-planning-instock-management', 'corporate-operations', 'customer-service', 'data-science', 'database-administration', 'design', 'economics', 'editorial-writing-content-management', 'facilities-maintenance-real-estate', 'finance-accounting', 'fulfillment-associate', 'fulfillment-operations-management', 'fulfillment-warehouse-associate', 'hardware-development', 'human-resources', 'investigation-loss-prevention', 'leadership-development-training', 'legal', 'machine-learning-science', 'marketing-pr', 'medical-health-safety', 'operations-it-support-engineering', 'procurement', 'project-program-product-management-non-tech', 'project-program-product-management-technical', 'public-policy', 'public-relations', 'research-science', 'sales-advertising-account-management', 'software-development', 'solutions-architect', 'supply-chain-transportation-management', 'systems-quality-security-engineering']],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['relevant', 'recent']],
}, total=False)

JobsAppleJobsJobDefaultParams = TypedDict('JobsAppleJobsJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsAppleJobsJobTextResponseParams = TypedDict('JobsAppleJobsJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsAppleJobsJobStreamParams = TypedDict('JobsAppleJobsJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsAppleJobsLocationsDefaultParams = TypedDict('JobsAppleJobsLocationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
}, total=False)

JobsAppleJobsLocationsTextResponseParams = TypedDict('JobsAppleJobsLocationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
}, total=False)

JobsAppleJobsLocationsStreamParams = TypedDict('JobsAppleJobsLocationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
}, total=False)

JobsAppleJobsSearchDefaultParams = TypedDict('JobsAppleJobsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

JobsAppleJobsSearchTextResponseParams = TypedDict('JobsAppleJobsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

JobsAppleJobsSearchStreamParams = TypedDict('JobsAppleJobsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

JobsArbeidsplassenAdDefaultParams = TypedDict('JobsArbeidsplassenAdDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsArbeidsplassenAdTextResponseParams = TypedDict('JobsArbeidsplassenAdTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsArbeidsplassenAdStreamParams = TypedDict('JobsArbeidsplassenAdStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsArbeidsplassenFiltersDefaultParams = TypedDict('JobsArbeidsplassenFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsArbeidsplassenFiltersTextResponseParams = TypedDict('JobsArbeidsplassenFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsArbeidsplassenFiltersStreamParams = TypedDict('JobsArbeidsplassenFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsArbeidsplassenLocationsDefaultParams = TypedDict('JobsArbeidsplassenLocationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsArbeidsplassenLocationsTextResponseParams = TypedDict('JobsArbeidsplassenLocationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsArbeidsplassenLocationsStreamParams = TypedDict('JobsArbeidsplassenLocationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsArbeidsplassenSearchDefaultParams = TypedDict('JobsArbeidsplassenSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[list[str]],
    'county': NotRequired[list[str]],
    'municipal': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'international': NotRequired[bool],
    'occupation_level1': NotRequired[list[str]],
    'occupation_level2': NotRequired[list[str]],
    'published': NotRequired[str],
    'sector': NotRequired[list[Literal['Offentlig', 'Privat', 'Ikke oppgitt']]],
    'extent': NotRequired[list[Literal['Heltid', 'Deltid', 'Ikke oppgitt']]],
    'engagement_type': NotRequired[list[Literal['Fast', 'Vikariat', 'Engasjement', 'Prosjekt', 'Åremål', 'Sesong', 'Feriejobb', 'Lærling', 'Trainee', 'Selvstendig næringsdrivende', 'Frilanser', 'Annet']]],
    'education': NotRequired[list[Literal['Ingen krav', 'Videregående', 'Fagbrev', 'Fagskole', 'Bachelor', 'Master', 'Forskningsgrad', 'Ikke oppgitt']]],
    'experience': NotRequired[list[Literal['ingen krav til arbeidserfaring', 'noe arbeidserfaring', 'mye arbeidserfaring', 'Ikke oppgitt']]],
    'remote': NotRequired[list[Literal['Kun hjemmekontor', 'Delvis hjemmekontor', 'Ingen mulighet for hjemmekontor', 'Ikke oppgitt']]],
    'work_language': NotRequired[list[Literal['Norsk', 'Engelsk', 'Skandinavisk', 'Samisk', 'Ikke oppgitt']]],
    'under18': NotRequired[list[Literal['true', 'false', 'Ikke oppgitt']]],
    'need_drivers_license': NotRequired[list[Literal['true', 'false', 'Ikke oppgitt']]],
    'summer_job': NotRequired[bool],
    'xmas_job': NotRequired[bool],
    'has_superrask_soknad': NotRequired[bool],
    'postcode': NotRequired[str],
    'distance': NotRequired[Literal[1, 3, 5, 7, 10, 20, 30, 50, 75, 100, 150]],
    'sort': NotRequired[Literal['relevant', 'published', 'expires']],
    'page': NotRequired[int],
    'size': NotRequired[Literal[25, 100]],
}, total=False)

JobsArbeidsplassenSearchTextResponseParams = TypedDict('JobsArbeidsplassenSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[list[str]],
    'county': NotRequired[list[str]],
    'municipal': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'international': NotRequired[bool],
    'occupation_level1': NotRequired[list[str]],
    'occupation_level2': NotRequired[list[str]],
    'published': NotRequired[str],
    'sector': NotRequired[list[Literal['Offentlig', 'Privat', 'Ikke oppgitt']]],
    'extent': NotRequired[list[Literal['Heltid', 'Deltid', 'Ikke oppgitt']]],
    'engagement_type': NotRequired[list[Literal['Fast', 'Vikariat', 'Engasjement', 'Prosjekt', 'Åremål', 'Sesong', 'Feriejobb', 'Lærling', 'Trainee', 'Selvstendig næringsdrivende', 'Frilanser', 'Annet']]],
    'education': NotRequired[list[Literal['Ingen krav', 'Videregående', 'Fagbrev', 'Fagskole', 'Bachelor', 'Master', 'Forskningsgrad', 'Ikke oppgitt']]],
    'experience': NotRequired[list[Literal['ingen krav til arbeidserfaring', 'noe arbeidserfaring', 'mye arbeidserfaring', 'Ikke oppgitt']]],
    'remote': NotRequired[list[Literal['Kun hjemmekontor', 'Delvis hjemmekontor', 'Ingen mulighet for hjemmekontor', 'Ikke oppgitt']]],
    'work_language': NotRequired[list[Literal['Norsk', 'Engelsk', 'Skandinavisk', 'Samisk', 'Ikke oppgitt']]],
    'under18': NotRequired[list[Literal['true', 'false', 'Ikke oppgitt']]],
    'need_drivers_license': NotRequired[list[Literal['true', 'false', 'Ikke oppgitt']]],
    'summer_job': NotRequired[bool],
    'xmas_job': NotRequired[bool],
    'has_superrask_soknad': NotRequired[bool],
    'postcode': NotRequired[str],
    'distance': NotRequired[Literal[1, 3, 5, 7, 10, 20, 30, 50, 75, 100, 150]],
    'sort': NotRequired[Literal['relevant', 'published', 'expires']],
    'page': NotRequired[int],
    'size': NotRequired[Literal[25, 100]],
}, total=False)

JobsArbeidsplassenSearchStreamParams = TypedDict('JobsArbeidsplassenSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[list[str]],
    'county': NotRequired[list[str]],
    'municipal': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'international': NotRequired[bool],
    'occupation_level1': NotRequired[list[str]],
    'occupation_level2': NotRequired[list[str]],
    'published': NotRequired[str],
    'sector': NotRequired[list[Literal['Offentlig', 'Privat', 'Ikke oppgitt']]],
    'extent': NotRequired[list[Literal['Heltid', 'Deltid', 'Ikke oppgitt']]],
    'engagement_type': NotRequired[list[Literal['Fast', 'Vikariat', 'Engasjement', 'Prosjekt', 'Åremål', 'Sesong', 'Feriejobb', 'Lærling', 'Trainee', 'Selvstendig næringsdrivende', 'Frilanser', 'Annet']]],
    'education': NotRequired[list[Literal['Ingen krav', 'Videregående', 'Fagbrev', 'Fagskole', 'Bachelor', 'Master', 'Forskningsgrad', 'Ikke oppgitt']]],
    'experience': NotRequired[list[Literal['ingen krav til arbeidserfaring', 'noe arbeidserfaring', 'mye arbeidserfaring', 'Ikke oppgitt']]],
    'remote': NotRequired[list[Literal['Kun hjemmekontor', 'Delvis hjemmekontor', 'Ingen mulighet for hjemmekontor', 'Ikke oppgitt']]],
    'work_language': NotRequired[list[Literal['Norsk', 'Engelsk', 'Skandinavisk', 'Samisk', 'Ikke oppgitt']]],
    'under18': NotRequired[list[Literal['true', 'false', 'Ikke oppgitt']]],
    'need_drivers_license': NotRequired[list[Literal['true', 'false', 'Ikke oppgitt']]],
    'summer_job': NotRequired[bool],
    'xmas_job': NotRequired[bool],
    'has_superrask_soknad': NotRequired[bool],
    'postcode': NotRequired[str],
    'distance': NotRequired[Literal[1, 3, 5, 7, 10, 20, 30, 50, 75, 100, 150]],
    'sort': NotRequired[Literal['relevant', 'published', 'expires']],
    'page': NotRequired[int],
    'size': NotRequired[Literal[25, 100]],
}, total=False)

JobsArbeitsagenturEmployerDefaultParams = TypedDict('JobsArbeitsagenturEmployerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'employer_hash': Required[str],
    'mit_praktikum': NotRequired[bool],
}, total=False)

JobsArbeitsagenturEmployerTextResponseParams = TypedDict('JobsArbeitsagenturEmployerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'employer_hash': Required[str],
    'mit_praktikum': NotRequired[bool],
}, total=False)

JobsArbeitsagenturEmployerStreamParams = TypedDict('JobsArbeitsagenturEmployerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'employer_hash': Required[str],
    'mit_praktikum': NotRequired[bool],
}, total=False)

JobsArbeitsagenturFiltersDefaultParams = TypedDict('JobsArbeitsagenturFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'suchbereich': NotRequired[Literal['jobs', 'ausbildung', 'praktika']],
}, total=False)

JobsArbeitsagenturFiltersTextResponseParams = TypedDict('JobsArbeitsagenturFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'suchbereich': NotRequired[Literal['jobs', 'ausbildung', 'praktika']],
}, total=False)

JobsArbeitsagenturFiltersStreamParams = TypedDict('JobsArbeitsagenturFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'suchbereich': NotRequired[Literal['jobs', 'ausbildung', 'praktika']],
}, total=False)

JobsArbeitsagenturInternshipsDefaultParams = TypedDict('JobsArbeitsagenturInternshipsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'was': NotRequired[str],
    'wo': NotRequired[str],
    'umkreis': NotRequired[int],
    'berufsfeld': NotRequired[list[str]],
    'beruf': NotRequired[list[str]],
    'branche': NotRequired[list[str]],
    'schlagworte': NotRequired[list[str]],
    'arbeitgeber': NotRequired[list[str]],
    'praktikumsart': NotRequired[list[Literal['Schülerpraktika', 'Freiwillige Praktika', 'Pflichtpraktika', 'Sonstige Praktika']]],
    'praktikumsort': NotRequired[list[str]],
    'sort': NotRequired[Literal['relevanz', 'entfernung']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsArbeitsagenturInternshipsTextResponseParams = TypedDict('JobsArbeitsagenturInternshipsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'was': NotRequired[str],
    'wo': NotRequired[str],
    'umkreis': NotRequired[int],
    'berufsfeld': NotRequired[list[str]],
    'beruf': NotRequired[list[str]],
    'branche': NotRequired[list[str]],
    'schlagworte': NotRequired[list[str]],
    'arbeitgeber': NotRequired[list[str]],
    'praktikumsart': NotRequired[list[Literal['Schülerpraktika', 'Freiwillige Praktika', 'Pflichtpraktika', 'Sonstige Praktika']]],
    'praktikumsort': NotRequired[list[str]],
    'sort': NotRequired[Literal['relevanz', 'entfernung']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsArbeitsagenturInternshipsStreamParams = TypedDict('JobsArbeitsagenturInternshipsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'was': NotRequired[str],
    'wo': NotRequired[str],
    'umkreis': NotRequired[int],
    'berufsfeld': NotRequired[list[str]],
    'beruf': NotRequired[list[str]],
    'branche': NotRequired[list[str]],
    'schlagworte': NotRequired[list[str]],
    'arbeitgeber': NotRequired[list[str]],
    'praktikumsart': NotRequired[list[Literal['Schülerpraktika', 'Freiwillige Praktika', 'Pflichtpraktika', 'Sonstige Praktika']]],
    'praktikumsort': NotRequired[list[str]],
    'sort': NotRequired[Literal['relevanz', 'entfernung']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsArbeitsagenturJobDefaultParams = TypedDict('JobsArbeitsagenturJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'refnr': Required[str],
}, total=False)

JobsArbeitsagenturJobTextResponseParams = TypedDict('JobsArbeitsagenturJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'refnr': Required[str],
}, total=False)

JobsArbeitsagenturJobStreamParams = TypedDict('JobsArbeitsagenturJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'refnr': Required[str],
}, total=False)

JobsArbeitsagenturJobsDefaultParams = TypedDict('JobsArbeitsagenturJobsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'was': NotRequired[str],
    'wo': NotRequired[str],
    'umkreis': NotRequired[int],
    'koordinaten': NotRequired[str],
    'suchbereich': NotRequired[Literal['jobs', 'ausbildung']],
    'angebotsart': NotRequired[list[Literal['1', '2', '4', '34']]],
    'befristung': NotRequired[list[Literal['1', '2', '3']]],
    'arbeitszeit': NotRequired[list[Literal['vz', 'tz', 'snw', 'mj']]],
    'veroeffentlichtseit': NotRequired[Literal['0', '1', '7', '14', '28']],
    'branche': NotRequired[list[Literal['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29']]],
    'berufsfeld': NotRequired[list[str]],
    'beruf': NotRequired[list[str]],
    'weitereberufe': NotRequired[list[str]],
    'arbeitgeber': NotRequired[list[str]],
    'kundennummer': NotRequired[str],
    'arbeitsort': NotRequired[list[str]],
    'eintrittsdatum': NotRequired[str],
    'zeitarbeit': NotRequired[bool],
    'pav': NotRequired[bool],
    'externestellenboersen': NotRequired[bool],
    'behinderung': NotRequired[bool],
    'quereinstieg': NotRequired[bool],
    'homeoffice': NotRequired[str],
    'verguetung': NotRequired[str],
    'ausbildungsverguetung': NotRequired[str],
    'schulbildung': NotRequired[Literal['0', '1', '11', '2', '12', '3', '4', '5', '6']],
    'ausbildungsart': NotRequired[list[Literal['0', '1', '2']]],
    'aktualisiert_vor': NotRequired[str],
    'sort': NotRequired[Literal['relevanz', 'veroeffdatum', 'moddatum', 'eintrittsdatum', 'entfernung']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsArbeitsagenturJobsTextResponseParams = TypedDict('JobsArbeitsagenturJobsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'was': NotRequired[str],
    'wo': NotRequired[str],
    'umkreis': NotRequired[int],
    'koordinaten': NotRequired[str],
    'suchbereich': NotRequired[Literal['jobs', 'ausbildung']],
    'angebotsart': NotRequired[list[Literal['1', '2', '4', '34']]],
    'befristung': NotRequired[list[Literal['1', '2', '3']]],
    'arbeitszeit': NotRequired[list[Literal['vz', 'tz', 'snw', 'mj']]],
    'veroeffentlichtseit': NotRequired[Literal['0', '1', '7', '14', '28']],
    'branche': NotRequired[list[Literal['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29']]],
    'berufsfeld': NotRequired[list[str]],
    'beruf': NotRequired[list[str]],
    'weitereberufe': NotRequired[list[str]],
    'arbeitgeber': NotRequired[list[str]],
    'kundennummer': NotRequired[str],
    'arbeitsort': NotRequired[list[str]],
    'eintrittsdatum': NotRequired[str],
    'zeitarbeit': NotRequired[bool],
    'pav': NotRequired[bool],
    'externestellenboersen': NotRequired[bool],
    'behinderung': NotRequired[bool],
    'quereinstieg': NotRequired[bool],
    'homeoffice': NotRequired[str],
    'verguetung': NotRequired[str],
    'ausbildungsverguetung': NotRequired[str],
    'schulbildung': NotRequired[Literal['0', '1', '11', '2', '12', '3', '4', '5', '6']],
    'ausbildungsart': NotRequired[list[Literal['0', '1', '2']]],
    'aktualisiert_vor': NotRequired[str],
    'sort': NotRequired[Literal['relevanz', 'veroeffdatum', 'moddatum', 'eintrittsdatum', 'entfernung']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsArbeitsagenturJobsStreamParams = TypedDict('JobsArbeitsagenturJobsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'was': NotRequired[str],
    'wo': NotRequired[str],
    'umkreis': NotRequired[int],
    'koordinaten': NotRequired[str],
    'suchbereich': NotRequired[Literal['jobs', 'ausbildung']],
    'angebotsart': NotRequired[list[Literal['1', '2', '4', '34']]],
    'befristung': NotRequired[list[Literal['1', '2', '3']]],
    'arbeitszeit': NotRequired[list[Literal['vz', 'tz', 'snw', 'mj']]],
    'veroeffentlichtseit': NotRequired[Literal['0', '1', '7', '14', '28']],
    'branche': NotRequired[list[Literal['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29']]],
    'berufsfeld': NotRequired[list[str]],
    'beruf': NotRequired[list[str]],
    'weitereberufe': NotRequired[list[str]],
    'arbeitgeber': NotRequired[list[str]],
    'kundennummer': NotRequired[str],
    'arbeitsort': NotRequired[list[str]],
    'eintrittsdatum': NotRequired[str],
    'zeitarbeit': NotRequired[bool],
    'pav': NotRequired[bool],
    'externestellenboersen': NotRequired[bool],
    'behinderung': NotRequired[bool],
    'quereinstieg': NotRequired[bool],
    'homeoffice': NotRequired[str],
    'verguetung': NotRequired[str],
    'ausbildungsverguetung': NotRequired[str],
    'schulbildung': NotRequired[Literal['0', '1', '11', '2', '12', '3', '4', '5', '6']],
    'ausbildungsart': NotRequired[list[Literal['0', '1', '2']]],
    'aktualisiert_vor': NotRequired[str],
    'sort': NotRequired[Literal['relevanz', 'veroeffdatum', 'moddatum', 'eintrittsdatum', 'entfernung']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsArbeitsagenturOccupationsDefaultParams = TypedDict('JobsArbeitsagenturOccupationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'suchbegriff': Required[str],
    'kind': NotRequired[Literal['arbeit', 'ausbildung']],
}, total=False)

JobsArbeitsagenturOccupationsTextResponseParams = TypedDict('JobsArbeitsagenturOccupationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'suchbegriff': Required[str],
    'kind': NotRequired[Literal['arbeit', 'ausbildung']],
}, total=False)

JobsArbeitsagenturOccupationsStreamParams = TypedDict('JobsArbeitsagenturOccupationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'suchbegriff': Required[str],
    'kind': NotRequired[Literal['arbeit', 'ausbildung']],
}, total=False)

JobsArbeitsagenturPlacesDefaultParams = TypedDict('JobsArbeitsagenturPlacesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'suchwort': NotRequired[str],
    'plz': NotRequired[str],
    'postfach': NotRequired[bool],
}, total=False)

JobsArbeitsagenturPlacesTextResponseParams = TypedDict('JobsArbeitsagenturPlacesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'suchwort': NotRequired[str],
    'plz': NotRequired[str],
    'postfach': NotRequired[bool],
}, total=False)

JobsArbeitsagenturPlacesStreamParams = TypedDict('JobsArbeitsagenturPlacesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'suchwort': NotRequired[str],
    'plz': NotRequired[str],
    'postfach': NotRequired[bool],
}, total=False)

JobsArbeitsagenturSuggestDefaultParams = TypedDict('JobsArbeitsagenturSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'suchbegriff': Required[str],
    'angebotsart': NotRequired[Literal['1', '2', '4', '34']],
    'typeahead': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

JobsArbeitsagenturSuggestTextResponseParams = TypedDict('JobsArbeitsagenturSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'suchbegriff': Required[str],
    'angebotsart': NotRequired[Literal['1', '2', '4', '34']],
    'typeahead': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

JobsArbeitsagenturSuggestStreamParams = TypedDict('JobsArbeitsagenturSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'suchbegriff': Required[str],
    'angebotsart': NotRequired[Literal['1', '2', '4', '34']],
    'typeahead': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

JobsBuscadordeempleoFiltersDefaultParams = TypedDict('JobsBuscadordeempleoFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'department': NotRequired[str],
}, total=False)

JobsBuscadordeempleoFiltersTextResponseParams = TypedDict('JobsBuscadordeempleoFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'department': NotRequired[str],
}, total=False)

JobsBuscadordeempleoFiltersStreamParams = TypedDict('JobsBuscadordeempleoFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'department': NotRequired[str],
}, total=False)

JobsBuscadordeempleoSearchDefaultParams = TypedDict('JobsBuscadordeempleoSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'department': NotRequired[str],
    'municipality': NotRequired[str],
    'education_level': NotRequired[str],
    'salary_range': NotRequired[str],
    'provider': NotRequired[str],
    'contract_type': NotRequired[str],
    'telework': NotRequired[Literal['true', 'false']],
    'published_since': NotRequired[str],
    'experience': NotRequired[Literal['up_to_6', 'over_6', 'up_to_24']],
    'internship': NotRequired[Literal['true', 'false']],
    'hydrocarbons': NotRequired[Literal['true', 'false']],
    'page': NotRequired[int],
}, total=False)

JobsBuscadordeempleoSearchTextResponseParams = TypedDict('JobsBuscadordeempleoSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'department': NotRequired[str],
    'municipality': NotRequired[str],
    'education_level': NotRequired[str],
    'salary_range': NotRequired[str],
    'provider': NotRequired[str],
    'contract_type': NotRequired[str],
    'telework': NotRequired[Literal['true', 'false']],
    'published_since': NotRequired[str],
    'experience': NotRequired[Literal['up_to_6', 'over_6', 'up_to_24']],
    'internship': NotRequired[Literal['true', 'false']],
    'hydrocarbons': NotRequired[Literal['true', 'false']],
    'page': NotRequired[int],
}, total=False)

JobsBuscadordeempleoSearchStreamParams = TypedDict('JobsBuscadordeempleoSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'department': NotRequired[str],
    'municipality': NotRequired[str],
    'education_level': NotRequired[str],
    'salary_range': NotRequired[str],
    'provider': NotRequired[str],
    'contract_type': NotRequired[str],
    'telework': NotRequired[Literal['true', 'false']],
    'published_since': NotRequired[str],
    'experience': NotRequired[Literal['up_to_6', 'over_6', 'up_to_24']],
    'internship': NotRequired[Literal['true', 'false']],
    'hydrocarbons': NotRequired[Literal['true', 'false']],
    'page': NotRequired[int],
}, total=False)

JobsBuscadordeempleoVacancyDefaultParams = TypedDict('JobsBuscadordeempleoVacancyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
}, total=False)

JobsBuscadordeempleoVacancyTextResponseParams = TypedDict('JobsBuscadordeempleoVacancyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
}, total=False)

JobsBuscadordeempleoVacancyStreamParams = TypedDict('JobsBuscadordeempleoVacancyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
}, total=False)

JobsDpsaCircularDefaultParams = TypedDict('JobsDpsaCircularDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'circular': Required[str],
}, total=False)

JobsDpsaCircularTextResponseParams = TypedDict('JobsDpsaCircularTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'circular': Required[str],
}, total=False)

JobsDpsaCircularStreamParams = TypedDict('JobsDpsaCircularStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'circular': Required[str],
}, total=False)

JobsDpsaCircularsDefaultParams = TypedDict('JobsDpsaCircularsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsDpsaCircularsTextResponseParams = TypedDict('JobsDpsaCircularsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsDpsaCircularsStreamParams = TypedDict('JobsDpsaCircularsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsDpsaPostDefaultParams = TypedDict('JobsDpsaPostDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'circular': Required[str],
    'section': Required[str],
    'post': Required[str],
}, total=False)

JobsDpsaPostTextResponseParams = TypedDict('JobsDpsaPostTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'circular': Required[str],
    'section': Required[str],
    'post': Required[str],
}, total=False)

JobsDpsaPostStreamParams = TypedDict('JobsDpsaPostStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'circular': Required[str],
    'section': Required[str],
    'post': Required[str],
}, total=False)

JobsDpsaPostsDefaultParams = TypedDict('JobsDpsaPostsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'circular': Required[str],
    'section': Required[str],
}, total=False)

JobsDpsaPostsTextResponseParams = TypedDict('JobsDpsaPostsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'circular': Required[str],
    'section': Required[str],
}, total=False)

JobsDpsaPostsStreamParams = TypedDict('JobsDpsaPostsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'circular': Required[str],
    'section': Required[str],
}, total=False)

JobsEuresFiltersDefaultParams = TypedDict('JobsEuresFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresFiltersTextResponseParams = TypedDict('JobsEuresFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresFiltersStreamParams = TypedDict('JobsEuresFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresJobDefaultParams = TypedDict('JobsEuresJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresJobTextResponseParams = TypedDict('JobsEuresJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresJobStreamParams = TypedDict('JobsEuresJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresLocationsDefaultParams = TypedDict('JobsEuresLocationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[str],
}, total=False)

JobsEuresLocationsTextResponseParams = TypedDict('JobsEuresLocationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[str],
}, total=False)

JobsEuresLocationsStreamParams = TypedDict('JobsEuresLocationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[str],
}, total=False)

JobsEuresOccupationsDefaultParams = TypedDict('JobsEuresOccupationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresOccupationsTextResponseParams = TypedDict('JobsEuresOccupationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresOccupationsStreamParams = TypedDict('JobsEuresOccupationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresSearchDefaultParams = TypedDict('JobsEuresSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'title': NotRequired[str],
    'description': NotRequired[str],
    'employer': NotRequired[str],
    'legal_id': NotRequired[str],
    'vacancy_id': NotRequired[str],
    'location_codes': NotRequired[str],
    'occupation_uris': NotRequired[str],
    'skill_uris': NotRequired[str],
    'experience_codes': NotRequired[str],
    'schedule_codes': NotRequired[str],
    'sector_codes': NotRequired[str],
    'education_codes': NotRequired[str],
    'offering_codes': NotRequired[str],
    'eures_flag': NotRequired[str],
    'benefit_codes': NotRequired[str],
    'languages': NotRequired[str],
    'min_posts': NotRequired[int],
    'published_within': NotRequired[Literal['LAST_DAY', 'LAST_THREE_DAYS', 'LAST_WEEK', 'LAST_MONTH']],
    'sort': NotRequired[Literal['BEST_MATCH', 'MOST_RECENT']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsEuresSearchTextResponseParams = TypedDict('JobsEuresSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'title': NotRequired[str],
    'description': NotRequired[str],
    'employer': NotRequired[str],
    'legal_id': NotRequired[str],
    'vacancy_id': NotRequired[str],
    'location_codes': NotRequired[str],
    'occupation_uris': NotRequired[str],
    'skill_uris': NotRequired[str],
    'experience_codes': NotRequired[str],
    'schedule_codes': NotRequired[str],
    'sector_codes': NotRequired[str],
    'education_codes': NotRequired[str],
    'offering_codes': NotRequired[str],
    'eures_flag': NotRequired[str],
    'benefit_codes': NotRequired[str],
    'languages': NotRequired[str],
    'min_posts': NotRequired[int],
    'published_within': NotRequired[Literal['LAST_DAY', 'LAST_THREE_DAYS', 'LAST_WEEK', 'LAST_MONTH']],
    'sort': NotRequired[Literal['BEST_MATCH', 'MOST_RECENT']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsEuresSearchStreamParams = TypedDict('JobsEuresSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'title': NotRequired[str],
    'description': NotRequired[str],
    'employer': NotRequired[str],
    'legal_id': NotRequired[str],
    'vacancy_id': NotRequired[str],
    'location_codes': NotRequired[str],
    'occupation_uris': NotRequired[str],
    'skill_uris': NotRequired[str],
    'experience_codes': NotRequired[str],
    'schedule_codes': NotRequired[str],
    'sector_codes': NotRequired[str],
    'education_codes': NotRequired[str],
    'offering_codes': NotRequired[str],
    'eures_flag': NotRequired[str],
    'benefit_codes': NotRequired[str],
    'languages': NotRequired[str],
    'min_posts': NotRequired[int],
    'published_within': NotRequired[Literal['LAST_DAY', 'LAST_THREE_DAYS', 'LAST_WEEK', 'LAST_MONTH']],
    'sort': NotRequired[Literal['BEST_MATCH', 'MOST_RECENT']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsEuresSkillsDefaultParams = TypedDict('JobsEuresSkillsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresSkillsTextResponseParams = TypedDict('JobsEuresSkillsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresSkillsStreamParams = TypedDict('JobsEuresSkillsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'language': NotRequired[Literal['bg', 'cs', 'da', 'de', 'el', 'en', 'es', 'et', 'fi', 'fr', 'ga', 'hr', 'hu', 'is', 'it', 'lt', 'lv', 'mt', 'nl', 'no', 'pl', 'pt', 'ro', 'sk', 'sl', 'sv']],
}, total=False)

JobsEuresStatsDefaultParams = TypedDict('JobsEuresStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['country', 'occupation', 'sector', 'skill']],
}, total=False)

JobsEuresStatsTextResponseParams = TypedDict('JobsEuresStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['country', 'occupation', 'sector', 'skill']],
}, total=False)

JobsEuresStatsStreamParams = TypedDict('JobsEuresStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['country', 'occupation', 'sector', 'skill']],
}, total=False)

JobsFindajobFiltersDefaultParams = TypedDict('JobsFindajobFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsFindajobFiltersTextResponseParams = TypedDict('JobsFindajobFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsFindajobFiltersStreamParams = TypedDict('JobsFindajobFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsFindajobJobDefaultParams = TypedDict('JobsFindajobJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsFindajobJobTextResponseParams = TypedDict('JobsFindajobJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsFindajobJobStreamParams = TypedDict('JobsFindajobJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsFindajobLocationsDefaultParams = TypedDict('JobsFindajobLocationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

JobsFindajobLocationsTextResponseParams = TypedDict('JobsFindajobLocationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

JobsFindajobLocationsStreamParams = TypedDict('JobsFindajobLocationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

JobsFindajobSearchDefaultParams = TypedDict('JobsFindajobSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'include_all_keywords': NotRequired[str],
    'exclude_keywords': NotRequired[str],
    'location': NotRequired[str],
    'location_id': NotRequired[str],
    'distance_miles': NotRequired[Literal[1, 3, 5, 10, 20, 40, 1000]],
    'posted_within_days': NotRequired[int],
    'job_types': NotRequired[str],
    'job_patterns': NotRequired[str],
    'job_bases': NotRequired[str],
    'categories': NotRequired[str],
    'salary_bands': NotRequired[str],
    'disability_confident': NotRequired[bool],
    'sort': NotRequired[Literal['RELEVANCE', 'DATE', 'SALARY_DESC', 'SALARY_ASC']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsFindajobSearchTextResponseParams = TypedDict('JobsFindajobSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'include_all_keywords': NotRequired[str],
    'exclude_keywords': NotRequired[str],
    'location': NotRequired[str],
    'location_id': NotRequired[str],
    'distance_miles': NotRequired[Literal[1, 3, 5, 10, 20, 40, 1000]],
    'posted_within_days': NotRequired[int],
    'job_types': NotRequired[str],
    'job_patterns': NotRequired[str],
    'job_bases': NotRequired[str],
    'categories': NotRequired[str],
    'salary_bands': NotRequired[str],
    'disability_confident': NotRequired[bool],
    'sort': NotRequired[Literal['RELEVANCE', 'DATE', 'SALARY_DESC', 'SALARY_ASC']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsFindajobSearchStreamParams = TypedDict('JobsFindajobSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'include_all_keywords': NotRequired[str],
    'exclude_keywords': NotRequired[str],
    'location': NotRequired[str],
    'location_id': NotRequired[str],
    'distance_miles': NotRequired[Literal[1, 3, 5, 10, 20, 40, 1000]],
    'posted_within_days': NotRequired[int],
    'job_types': NotRequired[str],
    'job_patterns': NotRequired[str],
    'job_bases': NotRequired[str],
    'categories': NotRequired[str],
    'salary_bands': NotRequired[str],
    'disability_confident': NotRequired[bool],
    'sort': NotRequired[Literal['RELEVANCE', 'DATE', 'SALARY_DESC', 'SALARY_ASC']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsGoogleJobsJobDefaultParams = TypedDict('JobsGoogleJobsJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsGoogleJobsJobTextResponseParams = TypedDict('JobsGoogleJobsJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsGoogleJobsJobStreamParams = TypedDict('JobsGoogleJobsJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsGoogleJobsSearchDefaultParams = TypedDict('JobsGoogleJobsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

JobsGoogleJobsSearchTextResponseParams = TypedDict('JobsGoogleJobsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

JobsGoogleJobsSearchStreamParams = TypedDict('JobsGoogleJobsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

JobsHelloworkCodesDefaultParams = TypedDict('JobsHelloworkCodesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['location', 'railway_line', 'labour_market', 'occupation', 'job_type', 'industry', 'licence']],
    'parent': NotRequired[str],
}, total=False)

JobsHelloworkCodesTextResponseParams = TypedDict('JobsHelloworkCodesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['location', 'railway_line', 'labour_market', 'occupation', 'job_type', 'industry', 'licence']],
    'parent': NotRequired[str],
}, total=False)

JobsHelloworkCodesStreamParams = TypedDict('JobsHelloworkCodesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['location', 'railway_line', 'labour_market', 'occupation', 'job_type', 'industry', 'licence']],
    'parent': NotRequired[str],
}, total=False)

JobsHelloworkFiltersDefaultParams = TypedDict('JobsHelloworkFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsHelloworkFiltersTextResponseParams = TypedDict('JobsHelloworkFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsHelloworkFiltersStreamParams = TypedDict('JobsHelloworkFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsHelloworkJobDefaultParams = TypedDict('JobsHelloworkJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'category_code': NotRequired[Literal['1', '2', '3', '4', '5']],
}, total=False)

JobsHelloworkJobTextResponseParams = TypedDict('JobsHelloworkJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'category_code': NotRequired[Literal['1', '2', '3', '4', '5']],
}, total=False)

JobsHelloworkJobStreamParams = TypedDict('JobsHelloworkJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'category_code': NotRequired[Literal['1', '2', '3', '4', '5']],
}, total=False)

JobsHelloworkSearchDefaultParams = TypedDict('JobsHelloworkSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': NotRequired[Literal['1', '5', '2', '3', '4']],
    'work_style': NotRequired[str],
    'location_codes': NotRequired[str],
    'railway_line_codes': NotRequired[str],
    'labour_market_codes': NotRequired[str],
    'keyword': NotRequired[str],
    'keyword_mode': NotRequired[Literal['0', '1']],
    'exclude_keyword': NotRequired[str],
    'keyword_fields': NotRequired[str],
    'job_types': NotRequired[str],
    'occupation_codes': NotRequired[str],
    'employment_types': NotRequired[str],
    'posted_within': NotRequired[str],
    'age': NotRequired[int],
    'age_requirement': NotRequired[str],
    'contract_periods': NotRequired[str],
    'contract_renewal': NotRequired[str],
    'renewal_conditions': NotRequired[str],
    'monthly_wage_min': NotRequired[int],
    'wage_includes_allowances': NotRequired[bool],
    'hourly_wage_min': NotRequired[int],
    'graduates_accepted': NotRequired[bool],
    'education': NotRequired[Literal['1', '2', '3', '4', '5', '6']],
    'no_education_required': NotRequired[bool],
    'no_experience_required': NotRequired[bool],
    'no_licence_required': NotRequired[bool],
    'driving_licence': NotRequired[str],
    'licence_codes': NotRequired[str],
    'exclude_licence_codes': NotRequired[str],
    'bonus': NotRequired[bool],
    'work_start': NotRequired[str],
    'work_end': NotRequired[str],
    'exclude_hour_types': NotRequired[str],
    'overtime': NotRequired[Literal['1', '2']],
    'overtime_max_hours': NotRequired[int],
    'weekly_work_days': NotRequired[int],
    'weekly_work_days_mode': NotRequired[Literal['1', '2', '3']],
    'holidays': NotRequired[str],
    'two_day_weekend': NotRequired[Literal['1', '2']],
    'annual_holidays_min': NotRequired[int],
    'dispatch': NotRequired[str],
    'insurance': NotRequired[str],
    'retirement_age': NotRequired[Literal['1', '2']],
    'retirement_age_min': NotRequired[int],
    'housing': NotRequired[str],
    'childcare': NotRequired[bool],
    'employees': NotRequired[Literal['1', '2', '3', '4']],
    'industry_codes': NotRequired[str],
    'other_conditions': NotRequired[str],
    'feature_group_code': NotRequired[str],
    'feature_codes': NotRequired[str],
    'pr_logos': NotRequired[str],
    'job_numbers': NotRequired[str],
    'office_number': NotRequired[str],
    'sort': NotRequired[Literal['1', '2', '3', '4', '5', '6']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[10, 30, 50]],
}, total=False)

JobsHelloworkSearchTextResponseParams = TypedDict('JobsHelloworkSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': NotRequired[Literal['1', '5', '2', '3', '4']],
    'work_style': NotRequired[str],
    'location_codes': NotRequired[str],
    'railway_line_codes': NotRequired[str],
    'labour_market_codes': NotRequired[str],
    'keyword': NotRequired[str],
    'keyword_mode': NotRequired[Literal['0', '1']],
    'exclude_keyword': NotRequired[str],
    'keyword_fields': NotRequired[str],
    'job_types': NotRequired[str],
    'occupation_codes': NotRequired[str],
    'employment_types': NotRequired[str],
    'posted_within': NotRequired[str],
    'age': NotRequired[int],
    'age_requirement': NotRequired[str],
    'contract_periods': NotRequired[str],
    'contract_renewal': NotRequired[str],
    'renewal_conditions': NotRequired[str],
    'monthly_wage_min': NotRequired[int],
    'wage_includes_allowances': NotRequired[bool],
    'hourly_wage_min': NotRequired[int],
    'graduates_accepted': NotRequired[bool],
    'education': NotRequired[Literal['1', '2', '3', '4', '5', '6']],
    'no_education_required': NotRequired[bool],
    'no_experience_required': NotRequired[bool],
    'no_licence_required': NotRequired[bool],
    'driving_licence': NotRequired[str],
    'licence_codes': NotRequired[str],
    'exclude_licence_codes': NotRequired[str],
    'bonus': NotRequired[bool],
    'work_start': NotRequired[str],
    'work_end': NotRequired[str],
    'exclude_hour_types': NotRequired[str],
    'overtime': NotRequired[Literal['1', '2']],
    'overtime_max_hours': NotRequired[int],
    'weekly_work_days': NotRequired[int],
    'weekly_work_days_mode': NotRequired[Literal['1', '2', '3']],
    'holidays': NotRequired[str],
    'two_day_weekend': NotRequired[Literal['1', '2']],
    'annual_holidays_min': NotRequired[int],
    'dispatch': NotRequired[str],
    'insurance': NotRequired[str],
    'retirement_age': NotRequired[Literal['1', '2']],
    'retirement_age_min': NotRequired[int],
    'housing': NotRequired[str],
    'childcare': NotRequired[bool],
    'employees': NotRequired[Literal['1', '2', '3', '4']],
    'industry_codes': NotRequired[str],
    'other_conditions': NotRequired[str],
    'feature_group_code': NotRequired[str],
    'feature_codes': NotRequired[str],
    'pr_logos': NotRequired[str],
    'job_numbers': NotRequired[str],
    'office_number': NotRequired[str],
    'sort': NotRequired[Literal['1', '2', '3', '4', '5', '6']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[10, 30, 50]],
}, total=False)

JobsHelloworkSearchStreamParams = TypedDict('JobsHelloworkSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': NotRequired[Literal['1', '5', '2', '3', '4']],
    'work_style': NotRequired[str],
    'location_codes': NotRequired[str],
    'railway_line_codes': NotRequired[str],
    'labour_market_codes': NotRequired[str],
    'keyword': NotRequired[str],
    'keyword_mode': NotRequired[Literal['0', '1']],
    'exclude_keyword': NotRequired[str],
    'keyword_fields': NotRequired[str],
    'job_types': NotRequired[str],
    'occupation_codes': NotRequired[str],
    'employment_types': NotRequired[str],
    'posted_within': NotRequired[str],
    'age': NotRequired[int],
    'age_requirement': NotRequired[str],
    'contract_periods': NotRequired[str],
    'contract_renewal': NotRequired[str],
    'renewal_conditions': NotRequired[str],
    'monthly_wage_min': NotRequired[int],
    'wage_includes_allowances': NotRequired[bool],
    'hourly_wage_min': NotRequired[int],
    'graduates_accepted': NotRequired[bool],
    'education': NotRequired[Literal['1', '2', '3', '4', '5', '6']],
    'no_education_required': NotRequired[bool],
    'no_experience_required': NotRequired[bool],
    'no_licence_required': NotRequired[bool],
    'driving_licence': NotRequired[str],
    'licence_codes': NotRequired[str],
    'exclude_licence_codes': NotRequired[str],
    'bonus': NotRequired[bool],
    'work_start': NotRequired[str],
    'work_end': NotRequired[str],
    'exclude_hour_types': NotRequired[str],
    'overtime': NotRequired[Literal['1', '2']],
    'overtime_max_hours': NotRequired[int],
    'weekly_work_days': NotRequired[int],
    'weekly_work_days_mode': NotRequired[Literal['1', '2', '3']],
    'holidays': NotRequired[str],
    'two_day_weekend': NotRequired[Literal['1', '2']],
    'annual_holidays_min': NotRequired[int],
    'dispatch': NotRequired[str],
    'insurance': NotRequired[str],
    'retirement_age': NotRequired[Literal['1', '2']],
    'retirement_age_min': NotRequired[int],
    'housing': NotRequired[str],
    'childcare': NotRequired[bool],
    'employees': NotRequired[Literal['1', '2', '3', '4']],
    'industry_codes': NotRequired[str],
    'other_conditions': NotRequired[str],
    'feature_group_code': NotRequired[str],
    'feature_codes': NotRequired[str],
    'pr_logos': NotRequired[str],
    'job_numbers': NotRequired[str],
    'office_number': NotRequired[str],
    'sort': NotRequired[Literal['1', '2', '3', '4', '5', '6']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[10, 30, 50]],
}, total=False)

JobsHkiesFiltersDefaultParams = TypedDict('JobsHkiesFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesFiltersTextResponseParams = TypedDict('JobsHkiesFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesFiltersStreamParams = TypedDict('JobsHkiesFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesJobDefaultParams = TypedDict('JobsHkiesJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesJobTextResponseParams = TypedDict('JobsHkiesJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesJobStreamParams = TypedDict('JobsHkiesJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesJobTitlesDefaultParams = TypedDict('JobsHkiesJobTitlesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'job_type': Required[str],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesJobTitlesTextResponseParams = TypedDict('JobsHkiesJobTitlesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'job_type': Required[str],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesJobTitlesStreamParams = TypedDict('JobsHkiesJobTitlesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'job_type': Required[str],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
}, total=False)

JobsHkiesSearchDefaultParams = TypedDict('JobsHkiesSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
    'keyword': NotRequired[str],
    'job_type': NotRequired[str],
    'job_titles': NotRequired[str],
    'industry': NotRequired[str],
    'districts': NotRequired[str],
    'include_anywhere': NotRequired[bool],
    'pay_term': NotRequired[Literal['M', 'W', 'D', 'H']],
    'salary_from': NotRequired[int],
    'salary_to': NotRequired[int],
    'abundant': NotRequired[bool],
    'work_hours_from': NotRequired[str],
    'work_hours_to': NotRequired[str],
    'work_days': NotRequired[Literal['0.5', '1', '2', '3', '4', '5', '5.5', '6']],
    'job_nature': NotRequired[str],
    'employment_term': NotRequired[str],
    'education_from': NotRequired[str],
    'education_to': NotRequired[str],
    'experience_from': NotRequired[str],
    'experience_to': NotRequired[str],
    'cantonese': NotRequired[Literal['8', '6', '4', '0']],
    'mandarin': NotRequired[Literal['8', '6', '4', '0']],
    'english': NotRequired[Literal['8', '6', '4', '0']],
    'chinese_read_write': NotRequired[Literal['8', '4', '3', '2', '1']],
    'english_read_write': NotRequired[Literal['8', '4', '3', '2', '1']],
    'other_language': NotRequired[str],
    'other_language_fluency': NotRequired[Literal['6', '8']],
    'special_programme': NotRequired[Literal['RTA', 'RTE']],
    'welcome_group': NotRequired[Literal['pref_elder', 'pref_em', 'pref_na', 'pref_rp']],
    'gba': NotRequired[Literal['Y', 'N']],
    'employment_agency': NotRequired[Literal['Y', 'N']],
    'online_application': NotRequired[bool],
    'posted_from': NotRequired[str],
    'posted_to': NotRequired[str],
    'sort': NotRequired[Literal['post_dt_desc', 'post_dt_asc', 'salary_desc', 'salary_asc', 'yr_exp_asc', 'yr_exp_desc', 'edu_lvl_asc', 'edu_lvl_desc']],
    'page': NotRequired[int],
}, total=False)

JobsHkiesSearchTextResponseParams = TypedDict('JobsHkiesSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
    'keyword': NotRequired[str],
    'job_type': NotRequired[str],
    'job_titles': NotRequired[str],
    'industry': NotRequired[str],
    'districts': NotRequired[str],
    'include_anywhere': NotRequired[bool],
    'pay_term': NotRequired[Literal['M', 'W', 'D', 'H']],
    'salary_from': NotRequired[int],
    'salary_to': NotRequired[int],
    'abundant': NotRequired[bool],
    'work_hours_from': NotRequired[str],
    'work_hours_to': NotRequired[str],
    'work_days': NotRequired[Literal['0.5', '1', '2', '3', '4', '5', '5.5', '6']],
    'job_nature': NotRequired[str],
    'employment_term': NotRequired[str],
    'education_from': NotRequired[str],
    'education_to': NotRequired[str],
    'experience_from': NotRequired[str],
    'experience_to': NotRequired[str],
    'cantonese': NotRequired[Literal['8', '6', '4', '0']],
    'mandarin': NotRequired[Literal['8', '6', '4', '0']],
    'english': NotRequired[Literal['8', '6', '4', '0']],
    'chinese_read_write': NotRequired[Literal['8', '4', '3', '2', '1']],
    'english_read_write': NotRequired[Literal['8', '4', '3', '2', '1']],
    'other_language': NotRequired[str],
    'other_language_fluency': NotRequired[Literal['6', '8']],
    'special_programme': NotRequired[Literal['RTA', 'RTE']],
    'welcome_group': NotRequired[Literal['pref_elder', 'pref_em', 'pref_na', 'pref_rp']],
    'gba': NotRequired[Literal['Y', 'N']],
    'employment_agency': NotRequired[Literal['Y', 'N']],
    'online_application': NotRequired[bool],
    'posted_from': NotRequired[str],
    'posted_to': NotRequired[str],
    'sort': NotRequired[Literal['post_dt_desc', 'post_dt_asc', 'salary_desc', 'salary_asc', 'yr_exp_asc', 'yr_exp_desc', 'edu_lvl_asc', 'edu_lvl_desc']],
    'page': NotRequired[int],
}, total=False)

JobsHkiesSearchStreamParams = TypedDict('JobsHkiesSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lang': NotRequired[Literal['en', 'tc', 'sc']],
    'keyword': NotRequired[str],
    'job_type': NotRequired[str],
    'job_titles': NotRequired[str],
    'industry': NotRequired[str],
    'districts': NotRequired[str],
    'include_anywhere': NotRequired[bool],
    'pay_term': NotRequired[Literal['M', 'W', 'D', 'H']],
    'salary_from': NotRequired[int],
    'salary_to': NotRequired[int],
    'abundant': NotRequired[bool],
    'work_hours_from': NotRequired[str],
    'work_hours_to': NotRequired[str],
    'work_days': NotRequired[Literal['0.5', '1', '2', '3', '4', '5', '5.5', '6']],
    'job_nature': NotRequired[str],
    'employment_term': NotRequired[str],
    'education_from': NotRequired[str],
    'education_to': NotRequired[str],
    'experience_from': NotRequired[str],
    'experience_to': NotRequired[str],
    'cantonese': NotRequired[Literal['8', '6', '4', '0']],
    'mandarin': NotRequired[Literal['8', '6', '4', '0']],
    'english': NotRequired[Literal['8', '6', '4', '0']],
    'chinese_read_write': NotRequired[Literal['8', '4', '3', '2', '1']],
    'english_read_write': NotRequired[Literal['8', '4', '3', '2', '1']],
    'other_language': NotRequired[str],
    'other_language_fluency': NotRequired[Literal['6', '8']],
    'special_programme': NotRequired[Literal['RTA', 'RTE']],
    'welcome_group': NotRequired[Literal['pref_elder', 'pref_em', 'pref_na', 'pref_rp']],
    'gba': NotRequired[Literal['Y', 'N']],
    'employment_agency': NotRequired[Literal['Y', 'N']],
    'online_application': NotRequired[bool],
    'posted_from': NotRequired[str],
    'posted_to': NotRequired[str],
    'sort': NotRequired[Literal['post_dt_desc', 'post_dt_asc', 'salary_desc', 'salary_asc', 'yr_exp_asc', 'yr_exp_desc', 'edu_lvl_asc', 'edu_lvl_desc']],
    'page': NotRequired[int],
}, total=False)

JobsIbmJobsFiltersDefaultParams = TypedDict('JobsIbmJobsFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsIbmJobsFiltersTextResponseParams = TypedDict('JobsIbmJobsFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsIbmJobsFiltersStreamParams = TypedDict('JobsIbmJobsFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsIbmJobsJobDefaultParams = TypedDict('JobsIbmJobsJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsIbmJobsJobTextResponseParams = TypedDict('JobsIbmJobsJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsIbmJobsJobStreamParams = TypedDict('JobsIbmJobsJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsIbmJobsSearchDefaultParams = TypedDict('JobsIbmJobsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'team': NotRequired[list[Literal['Cloud', 'Consulting', 'Data & Analytics', 'Design & UX', 'Enterprise Operations', 'Infrastructure & Technology', 'Product Management', 'Project Management', 'Research', 'Sales', 'Security', 'Software Engineering']]],
    'experience_level': NotRequired[list[Literal['Entry Level', 'Internship', 'Professional']]],
    'work_arrangement': NotRequired[list[Literal['Hybrid', 'Remote']]],
    'country': NotRequired[list[str]],
    'sort': NotRequired[Literal['relevance', 'newest', 'oldest', 'title_asc', 'title_desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsIbmJobsSearchTextResponseParams = TypedDict('JobsIbmJobsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'team': NotRequired[list[Literal['Cloud', 'Consulting', 'Data & Analytics', 'Design & UX', 'Enterprise Operations', 'Infrastructure & Technology', 'Product Management', 'Project Management', 'Research', 'Sales', 'Security', 'Software Engineering']]],
    'experience_level': NotRequired[list[Literal['Entry Level', 'Internship', 'Professional']]],
    'work_arrangement': NotRequired[list[Literal['Hybrid', 'Remote']]],
    'country': NotRequired[list[str]],
    'sort': NotRequired[Literal['relevance', 'newest', 'oldest', 'title_asc', 'title_desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsIbmJobsSearchStreamParams = TypedDict('JobsIbmJobsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'team': NotRequired[list[Literal['Cloud', 'Consulting', 'Data & Analytics', 'Design & UX', 'Enterprise Operations', 'Infrastructure & Technology', 'Product Management', 'Project Management', 'Research', 'Sales', 'Security', 'Software Engineering']]],
    'experience_level': NotRequired[list[Literal['Entry Level', 'Internship', 'Professional']]],
    'work_arrangement': NotRequired[list[Literal['Hybrid', 'Remote']]],
    'country': NotRequired[list[str]],
    'sort': NotRequired[Literal['relevance', 'newest', 'oldest', 'title_asc', 'title_desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsIndeedCountriesDefaultParams = TypedDict('JobsIndeedCountriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsIndeedCountriesTextResponseParams = TypedDict('JobsIndeedCountriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsIndeedCountriesStreamParams = TypedDict('JobsIndeedCountriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsIndeedJobDefaultParams = TypedDict('JobsIndeedJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'jk': Required[str],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIndeedJobTextResponseParams = TypedDict('JobsIndeedJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'jk': Required[str],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIndeedJobStreamParams = TypedDict('JobsIndeedJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'jk': Required[str],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIndeedLocationsSuggestDefaultParams = TypedDict('JobsIndeedLocationsSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIndeedLocationsSuggestTextResponseParams = TypedDict('JobsIndeedLocationsSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIndeedLocationsSuggestStreamParams = TypedDict('JobsIndeedLocationsSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIndeedSearchDefaultParams = TypedDict('JobsIndeedSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'l': NotRequired[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
    'radius': NotRequired[int],
    'fromage': NotRequired[int],
    'cursor': NotRequired[str],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIndeedSearchTextResponseParams = TypedDict('JobsIndeedSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'l': NotRequired[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
    'radius': NotRequired[int],
    'fromage': NotRequired[int],
    'cursor': NotRequired[str],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIndeedSearchStreamParams = TypedDict('JobsIndeedSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'l': NotRequired[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'date']],
    'radius': NotRequired[int],
    'fromage': NotRequired[int],
    'cursor': NotRequired[str],
    'limit': NotRequired[int],
    'country': NotRequired[Literal['AE', 'AQ', 'AR', 'AT', 'AU', 'BE', 'BH', 'BR', 'CA', 'CH', 'CL', 'CN', 'CO', 'CR', 'CZ', 'DE', 'DK', 'EC', 'EG', 'ES', 'FI', 'FR', 'GB', 'GR', 'HK', 'HU', 'ID', 'IE', 'IL', 'IN', 'IT', 'JP', 'KR', 'KW', 'LU', 'MA', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PA', 'PE', 'PH', 'PK', 'PL', 'PT', 'QA', 'RO', 'SA', 'SE', 'SG', 'TH', 'TR', 'TW', 'UA', 'US', 'UY', 'VE', 'VN', 'ZA']],
    'locale': NotRequired[str],
}, total=False)

JobsIskurDistrictsDefaultParams = TypedDict('JobsIskurDistrictsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'province': Required[Literal['1', '2', '3', '4', '68', '5', '6', '7', '75', '8', '9', '10', '74', '72', '69', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '81', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '76', '32', '34', '35', '46', '78', '70', '36', '37', '38', '71', '39', '40', '79', '41', '42', '43', '44', '45', '47', '33', '48', '49', '50', '51', '52', '80', '53', '54', '55', '56', '57', '58', '63', '73', '59', '60', '61', '62', '64', '65', '77', '66', '67']],
}, total=False)

JobsIskurDistrictsTextResponseParams = TypedDict('JobsIskurDistrictsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'province': Required[Literal['1', '2', '3', '4', '68', '5', '6', '7', '75', '8', '9', '10', '74', '72', '69', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '81', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '76', '32', '34', '35', '46', '78', '70', '36', '37', '38', '71', '39', '40', '79', '41', '42', '43', '44', '45', '47', '33', '48', '49', '50', '51', '52', '80', '53', '54', '55', '56', '57', '58', '63', '73', '59', '60', '61', '62', '64', '65', '77', '66', '67']],
}, total=False)

JobsIskurDistrictsStreamParams = TypedDict('JobsIskurDistrictsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'province': Required[Literal['1', '2', '3', '4', '68', '5', '6', '7', '75', '8', '9', '10', '74', '72', '69', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '81', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '76', '32', '34', '35', '46', '78', '70', '36', '37', '38', '71', '39', '40', '79', '41', '42', '43', '44', '45', '47', '33', '48', '49', '50', '51', '52', '80', '53', '54', '55', '56', '57', '58', '63', '73', '59', '60', '61', '62', '64', '65', '77', '66', '67']],
}, total=False)

JobsIskurFiltersDefaultParams = TypedDict('JobsIskurFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsIskurFiltersTextResponseParams = TypedDict('JobsIskurFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsIskurFiltersStreamParams = TypedDict('JobsIskurFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsIskurJobDefaultParams = TypedDict('JobsIskurJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsIskurJobTextResponseParams = TypedDict('JobsIskurJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsIskurJobStreamParams = TypedDict('JobsIskurJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsIskurOccupationsDefaultParams = TypedDict('JobsIskurOccupationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

JobsIskurOccupationsTextResponseParams = TypedDict('JobsIskurOccupationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

JobsIskurOccupationsStreamParams = TypedDict('JobsIskurOccupationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

JobsIskurSearchDefaultParams = TypedDict('JobsIskurSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'province': NotRequired[Literal['1', '2', '3', '4', '68', '5', '6', '7', '75', '8', '9', '10', '74', '72', '69', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '81', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '76', '32', '34', '35', '46', '78', '70', '36', '37', '38', '71', '39', '40', '79', '41', '42', '43', '44', '45', '47', '33', '48', '49', '50', '51', '52', '80', '53', '54', '55', '56', '57', '58', '63', '73', '59', '60', '61', '62', '64', '65', '77', '66', '67']],
    'district': NotRequired[str],
    'occupation': NotRequired[str],
    'occupation_specialty': NotRequired[str],
    'employer_type': NotRequired[Literal['private', 'public']],
    'disability_only': NotRequired[bool],
    'shift_work': NotRequired[bool],
    'posting_no': NotRequired[str],
    'employer_name': NotRequired[str],
    'work_type': NotRequired[Literal['full_time', 'part_time']],
    'work_location': NotRequired[Literal['domestic', 'abroad']],
    'country': NotRequired[Literal['68', '2', '1', '693', '694', '695', '696', '3', '4', '5', '6', '697', '698', '233', '699', '132', '9', '700', '701', '0', '7', '702', '312', '703', '704', '705', '10', '706', '707', '708', '67', '113', '709', '710', '11', '12', '806', '999', '711', '712', '713', '714', '715', '716', '717', '212', '718', '719', '152', '70', '720', '721', '722', '723', '13', '14', '15', '724', '72', '292', '725', '726', '792', '793', '16', '794', '807', '795', '61', '796', '69', '172', '17', '797', '18', '19', '20', '21', '60', '22', '23', '24', '25', '26', '799', '800', '192', '801', '232', '28', '352', '29', '30', '802', '32', '803', '804', '805', '33', '332', '809', '34', '31', '808', '810', '811', '812', '813', '814', '35', '815', '816', '36', '37', '38', '817', '65', '818', '58', '39', '73', '40', '819', '820', '821', '66', '822', '59', '372', '823', '252', '824', '825', '826', '827', '56', '828', '41', '829', '42', '830', '43', '44', '831', '45', '832', '833', '834', '57', '835', '46', '836', '47', '840', '837', '839', '841', '842', '843', '844', '845', '846', '193', '847', '892', '848', '849', '594', '850', '64', '851', '92', '48', '852', '853', '71', '992', '63', '50', '51', '893', '854', '855', '112', '856', '8', '52', '593', '53', '54', '857', '55', '858', '859', '272', '861', '27', '62', '862', '49', '392', '863', '864']],
    'posted_within': NotRequired[Literal['all', '24h', '1w', '15d']],
    'education': NotRequired[Literal['5', '6', '8', '4', '3', '7', '1', '2', '10']],
    'sort': NotRequired[Literal['default', 'deadline_asc', 'deadline_desc']],
    'page': NotRequired[int],
}, total=False)

JobsIskurSearchTextResponseParams = TypedDict('JobsIskurSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'province': NotRequired[Literal['1', '2', '3', '4', '68', '5', '6', '7', '75', '8', '9', '10', '74', '72', '69', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '81', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '76', '32', '34', '35', '46', '78', '70', '36', '37', '38', '71', '39', '40', '79', '41', '42', '43', '44', '45', '47', '33', '48', '49', '50', '51', '52', '80', '53', '54', '55', '56', '57', '58', '63', '73', '59', '60', '61', '62', '64', '65', '77', '66', '67']],
    'district': NotRequired[str],
    'occupation': NotRequired[str],
    'occupation_specialty': NotRequired[str],
    'employer_type': NotRequired[Literal['private', 'public']],
    'disability_only': NotRequired[bool],
    'shift_work': NotRequired[bool],
    'posting_no': NotRequired[str],
    'employer_name': NotRequired[str],
    'work_type': NotRequired[Literal['full_time', 'part_time']],
    'work_location': NotRequired[Literal['domestic', 'abroad']],
    'country': NotRequired[Literal['68', '2', '1', '693', '694', '695', '696', '3', '4', '5', '6', '697', '698', '233', '699', '132', '9', '700', '701', '0', '7', '702', '312', '703', '704', '705', '10', '706', '707', '708', '67', '113', '709', '710', '11', '12', '806', '999', '711', '712', '713', '714', '715', '716', '717', '212', '718', '719', '152', '70', '720', '721', '722', '723', '13', '14', '15', '724', '72', '292', '725', '726', '792', '793', '16', '794', '807', '795', '61', '796', '69', '172', '17', '797', '18', '19', '20', '21', '60', '22', '23', '24', '25', '26', '799', '800', '192', '801', '232', '28', '352', '29', '30', '802', '32', '803', '804', '805', '33', '332', '809', '34', '31', '808', '810', '811', '812', '813', '814', '35', '815', '816', '36', '37', '38', '817', '65', '818', '58', '39', '73', '40', '819', '820', '821', '66', '822', '59', '372', '823', '252', '824', '825', '826', '827', '56', '828', '41', '829', '42', '830', '43', '44', '831', '45', '832', '833', '834', '57', '835', '46', '836', '47', '840', '837', '839', '841', '842', '843', '844', '845', '846', '193', '847', '892', '848', '849', '594', '850', '64', '851', '92', '48', '852', '853', '71', '992', '63', '50', '51', '893', '854', '855', '112', '856', '8', '52', '593', '53', '54', '857', '55', '858', '859', '272', '861', '27', '62', '862', '49', '392', '863', '864']],
    'posted_within': NotRequired[Literal['all', '24h', '1w', '15d']],
    'education': NotRequired[Literal['5', '6', '8', '4', '3', '7', '1', '2', '10']],
    'sort': NotRequired[Literal['default', 'deadline_asc', 'deadline_desc']],
    'page': NotRequired[int],
}, total=False)

JobsIskurSearchStreamParams = TypedDict('JobsIskurSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'province': NotRequired[Literal['1', '2', '3', '4', '68', '5', '6', '7', '75', '8', '9', '10', '74', '72', '69', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '81', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '76', '32', '34', '35', '46', '78', '70', '36', '37', '38', '71', '39', '40', '79', '41', '42', '43', '44', '45', '47', '33', '48', '49', '50', '51', '52', '80', '53', '54', '55', '56', '57', '58', '63', '73', '59', '60', '61', '62', '64', '65', '77', '66', '67']],
    'district': NotRequired[str],
    'occupation': NotRequired[str],
    'occupation_specialty': NotRequired[str],
    'employer_type': NotRequired[Literal['private', 'public']],
    'disability_only': NotRequired[bool],
    'shift_work': NotRequired[bool],
    'posting_no': NotRequired[str],
    'employer_name': NotRequired[str],
    'work_type': NotRequired[Literal['full_time', 'part_time']],
    'work_location': NotRequired[Literal['domestic', 'abroad']],
    'country': NotRequired[Literal['68', '2', '1', '693', '694', '695', '696', '3', '4', '5', '6', '697', '698', '233', '699', '132', '9', '700', '701', '0', '7', '702', '312', '703', '704', '705', '10', '706', '707', '708', '67', '113', '709', '710', '11', '12', '806', '999', '711', '712', '713', '714', '715', '716', '717', '212', '718', '719', '152', '70', '720', '721', '722', '723', '13', '14', '15', '724', '72', '292', '725', '726', '792', '793', '16', '794', '807', '795', '61', '796', '69', '172', '17', '797', '18', '19', '20', '21', '60', '22', '23', '24', '25', '26', '799', '800', '192', '801', '232', '28', '352', '29', '30', '802', '32', '803', '804', '805', '33', '332', '809', '34', '31', '808', '810', '811', '812', '813', '814', '35', '815', '816', '36', '37', '38', '817', '65', '818', '58', '39', '73', '40', '819', '820', '821', '66', '822', '59', '372', '823', '252', '824', '825', '826', '827', '56', '828', '41', '829', '42', '830', '43', '44', '831', '45', '832', '833', '834', '57', '835', '46', '836', '47', '840', '837', '839', '841', '842', '843', '844', '845', '846', '193', '847', '892', '848', '849', '594', '850', '64', '851', '92', '48', '852', '853', '71', '992', '63', '50', '51', '893', '854', '855', '112', '856', '8', '52', '593', '53', '54', '857', '55', '858', '859', '272', '861', '27', '62', '862', '49', '392', '863', '864']],
    'posted_within': NotRequired[Literal['all', '24h', '1w', '15d']],
    'education': NotRequired[Literal['5', '6', '8', '4', '3', '7', '1', '2', '10']],
    'sort': NotRequired[Literal['default', 'deadline_asc', 'deadline_desc']],
    'page': NotRequired[int],
}, total=False)

JobsJobbankJobDefaultParams = TypedDict('JobsJobbankJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankJobTextResponseParams = TypedDict('JobsJobbankJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankJobStreamParams = TypedDict('JobsJobbankJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankJobTitlesSuggestDefaultParams = TypedDict('JobsJobbankJobTitlesSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'size': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankJobTitlesSuggestTextResponseParams = TypedDict('JobsJobbankJobTitlesSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'size': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankJobTitlesSuggestStreamParams = TypedDict('JobsJobbankJobTitlesSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'size': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankJobHowToApplyDefaultParams = TypedDict('JobsJobbankJobHowToApplyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankJobHowToApplyTextResponseParams = TypedDict('JobsJobbankJobHowToApplyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankJobHowToApplyStreamParams = TypedDict('JobsJobbankJobHowToApplyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankLocationsSuggestDefaultParams = TypedDict('JobsJobbankLocationsSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'size': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankLocationsSuggestTextResponseParams = TypedDict('JobsJobbankLocationsSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'size': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankLocationsSuggestStreamParams = TypedDict('JobsJobbankLocationsSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'size': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankSearchDefaultParams = TypedDict('JobsJobbankSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'province': NotRequired[list[Literal['AB', 'BC', 'MB', 'NB', 'NL', 'NT', 'NS', 'NU', 'ON', 'PE', 'QC', 'SK', 'YT']]],
    'city_id': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'distance': NotRequired[int],
    'date_posted': NotRequired[Literal['2', '30', '+30']],
    'job_source': NotRequired[list[Literal['16', '¬16']]],
    'employer_type': NotRequired[list[Literal['3', '4', '5', '¬1']]],
    'work_period': NotRequired[list[Literal['F', 'P', 'X']]],
    'work_term': NotRequired[list[Literal['P', 'T', 'S', 'C', 'X']]],
    'experience': NotRequired[list[Literal['0', '1', '2', '3']]],
    'work_language': NotRequired[list[Literal['E', 'F', 'B', 'X']]],
    'education': NotRequired[list[Literal['A', 'B', 'C', '1']]],
    'salary': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E', 'X']]],
    'hourly_wage': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E']]],
    'shift': NotRequired[list[Literal['D', 'M', 'W', 'E', 'O', 'S', 'N', 'C', 'T', 'F']]],
    'apply_method': NotRequired[list[Literal['resumesharing', 'email', 'mail', 'online', 'inperson', 'phone', 'fax']]],
    'job_group': NotRequired[list[Literal['student_jobs', 'exclude_student_jobs', 'apprentice_jobs', 'exclude_apprentice_jobs', 'ongoing_recruitment', 'canadians_and_authorized_workers', 'international_candidates', 'indigenous_people', 'persons_with_disabilities', 'newcomers', 'older_workers', 'veterans', 'youth', 'visible_minority']]],
    'noc': NotRequired[list[str]],
    'skill_category': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'sort': NotRequired[Literal['best_match', 'date']],
    'page': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankSearchTextResponseParams = TypedDict('JobsJobbankSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'province': NotRequired[list[Literal['AB', 'BC', 'MB', 'NB', 'NL', 'NT', 'NS', 'NU', 'ON', 'PE', 'QC', 'SK', 'YT']]],
    'city_id': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'distance': NotRequired[int],
    'date_posted': NotRequired[Literal['2', '30', '+30']],
    'job_source': NotRequired[list[Literal['16', '¬16']]],
    'employer_type': NotRequired[list[Literal['3', '4', '5', '¬1']]],
    'work_period': NotRequired[list[Literal['F', 'P', 'X']]],
    'work_term': NotRequired[list[Literal['P', 'T', 'S', 'C', 'X']]],
    'experience': NotRequired[list[Literal['0', '1', '2', '3']]],
    'work_language': NotRequired[list[Literal['E', 'F', 'B', 'X']]],
    'education': NotRequired[list[Literal['A', 'B', 'C', '1']]],
    'salary': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E', 'X']]],
    'hourly_wage': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E']]],
    'shift': NotRequired[list[Literal['D', 'M', 'W', 'E', 'O', 'S', 'N', 'C', 'T', 'F']]],
    'apply_method': NotRequired[list[Literal['resumesharing', 'email', 'mail', 'online', 'inperson', 'phone', 'fax']]],
    'job_group': NotRequired[list[Literal['student_jobs', 'exclude_student_jobs', 'apprentice_jobs', 'exclude_apprentice_jobs', 'ongoing_recruitment', 'canadians_and_authorized_workers', 'international_candidates', 'indigenous_people', 'persons_with_disabilities', 'newcomers', 'older_workers', 'veterans', 'youth', 'visible_minority']]],
    'noc': NotRequired[list[str]],
    'skill_category': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'sort': NotRequired[Literal['best_match', 'date']],
    'page': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankSearchStreamParams = TypedDict('JobsJobbankSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'province': NotRequired[list[Literal['AB', 'BC', 'MB', 'NB', 'NL', 'NT', 'NS', 'NU', 'ON', 'PE', 'QC', 'SK', 'YT']]],
    'city_id': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'distance': NotRequired[int],
    'date_posted': NotRequired[Literal['2', '30', '+30']],
    'job_source': NotRequired[list[Literal['16', '¬16']]],
    'employer_type': NotRequired[list[Literal['3', '4', '5', '¬1']]],
    'work_period': NotRequired[list[Literal['F', 'P', 'X']]],
    'work_term': NotRequired[list[Literal['P', 'T', 'S', 'C', 'X']]],
    'experience': NotRequired[list[Literal['0', '1', '2', '3']]],
    'work_language': NotRequired[list[Literal['E', 'F', 'B', 'X']]],
    'education': NotRequired[list[Literal['A', 'B', 'C', '1']]],
    'salary': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E', 'X']]],
    'hourly_wage': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E']]],
    'shift': NotRequired[list[Literal['D', 'M', 'W', 'E', 'O', 'S', 'N', 'C', 'T', 'F']]],
    'apply_method': NotRequired[list[Literal['resumesharing', 'email', 'mail', 'online', 'inperson', 'phone', 'fax']]],
    'job_group': NotRequired[list[Literal['student_jobs', 'exclude_student_jobs', 'apprentice_jobs', 'exclude_apprentice_jobs', 'ongoing_recruitment', 'canadians_and_authorized_workers', 'international_candidates', 'indigenous_people', 'persons_with_disabilities', 'newcomers', 'older_workers', 'veterans', 'youth', 'visible_minority']]],
    'noc': NotRequired[list[str]],
    'skill_category': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'sort': NotRequired[Literal['best_match', 'date']],
    'page': NotRequired[int],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankSearchFacetsDefaultParams = TypedDict('JobsJobbankSearchFacetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'province': NotRequired[list[Literal['AB', 'BC', 'MB', 'NB', 'NL', 'NT', 'NS', 'NU', 'ON', 'PE', 'QC', 'SK', 'YT']]],
    'city_id': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'distance': NotRequired[int],
    'date_posted': NotRequired[Literal['2', '30', '+30']],
    'job_source': NotRequired[list[Literal['16', '¬16']]],
    'employer_type': NotRequired[list[Literal['3', '4', '5', '¬1']]],
    'work_period': NotRequired[list[Literal['F', 'P', 'X']]],
    'work_term': NotRequired[list[Literal['P', 'T', 'S', 'C', 'X']]],
    'experience': NotRequired[list[Literal['0', '1', '2', '3']]],
    'work_language': NotRequired[list[Literal['E', 'F', 'B', 'X']]],
    'education': NotRequired[list[Literal['A', 'B', 'C', '1']]],
    'salary': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E', 'X']]],
    'hourly_wage': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E']]],
    'shift': NotRequired[list[Literal['D', 'M', 'W', 'E', 'O', 'S', 'N', 'C', 'T', 'F']]],
    'apply_method': NotRequired[list[Literal['resumesharing', 'email', 'mail', 'online', 'inperson', 'phone', 'fax']]],
    'job_group': NotRequired[list[Literal['student_jobs', 'exclude_student_jobs', 'apprentice_jobs', 'exclude_apprentice_jobs', 'ongoing_recruitment', 'canadians_and_authorized_workers', 'international_candidates', 'indigenous_people', 'persons_with_disabilities', 'newcomers', 'older_workers', 'veterans', 'youth', 'visible_minority']]],
    'noc': NotRequired[list[str]],
    'skill_category': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'sort': NotRequired[Literal['best_match', 'date']],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankSearchFacetsTextResponseParams = TypedDict('JobsJobbankSearchFacetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'province': NotRequired[list[Literal['AB', 'BC', 'MB', 'NB', 'NL', 'NT', 'NS', 'NU', 'ON', 'PE', 'QC', 'SK', 'YT']]],
    'city_id': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'distance': NotRequired[int],
    'date_posted': NotRequired[Literal['2', '30', '+30']],
    'job_source': NotRequired[list[Literal['16', '¬16']]],
    'employer_type': NotRequired[list[Literal['3', '4', '5', '¬1']]],
    'work_period': NotRequired[list[Literal['F', 'P', 'X']]],
    'work_term': NotRequired[list[Literal['P', 'T', 'S', 'C', 'X']]],
    'experience': NotRequired[list[Literal['0', '1', '2', '3']]],
    'work_language': NotRequired[list[Literal['E', 'F', 'B', 'X']]],
    'education': NotRequired[list[Literal['A', 'B', 'C', '1']]],
    'salary': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E', 'X']]],
    'hourly_wage': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E']]],
    'shift': NotRequired[list[Literal['D', 'M', 'W', 'E', 'O', 'S', 'N', 'C', 'T', 'F']]],
    'apply_method': NotRequired[list[Literal['resumesharing', 'email', 'mail', 'online', 'inperson', 'phone', 'fax']]],
    'job_group': NotRequired[list[Literal['student_jobs', 'exclude_student_jobs', 'apprentice_jobs', 'exclude_apprentice_jobs', 'ongoing_recruitment', 'canadians_and_authorized_workers', 'international_candidates', 'indigenous_people', 'persons_with_disabilities', 'newcomers', 'older_workers', 'veterans', 'youth', 'visible_minority']]],
    'noc': NotRequired[list[str]],
    'skill_category': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'sort': NotRequired[Literal['best_match', 'date']],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobbankSearchFacetsStreamParams = TypedDict('JobsJobbankSearchFacetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'province': NotRequired[list[Literal['AB', 'BC', 'MB', 'NB', 'NL', 'NT', 'NS', 'NU', 'ON', 'PE', 'QC', 'SK', 'YT']]],
    'city_id': NotRequired[str],
    'postal_code': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'distance': NotRequired[int],
    'date_posted': NotRequired[Literal['2', '30', '+30']],
    'job_source': NotRequired[list[Literal['16', '¬16']]],
    'employer_type': NotRequired[list[Literal['3', '4', '5', '¬1']]],
    'work_period': NotRequired[list[Literal['F', 'P', 'X']]],
    'work_term': NotRequired[list[Literal['P', 'T', 'S', 'C', 'X']]],
    'experience': NotRequired[list[Literal['0', '1', '2', '3']]],
    'work_language': NotRequired[list[Literal['E', 'F', 'B', 'X']]],
    'education': NotRequired[list[Literal['A', 'B', 'C', '1']]],
    'salary': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E', 'X']]],
    'hourly_wage': NotRequired[list[Literal['A', 'B', 'C', 'D', 'E']]],
    'shift': NotRequired[list[Literal['D', 'M', 'W', 'E', 'O', 'S', 'N', 'C', 'T', 'F']]],
    'apply_method': NotRequired[list[Literal['resumesharing', 'email', 'mail', 'online', 'inperson', 'phone', 'fax']]],
    'job_group': NotRequired[list[Literal['student_jobs', 'exclude_student_jobs', 'apprentice_jobs', 'exclude_apprentice_jobs', 'ongoing_recruitment', 'canadians_and_authorized_workers', 'international_candidates', 'indigenous_people', 'persons_with_disabilities', 'newcomers', 'older_workers', 'veterans', 'youth', 'visible_minority']]],
    'noc': NotRequired[list[str]],
    'skill_category': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'sort': NotRequired[Literal['best_match', 'date']],
    'lang': NotRequired[Literal['en', 'fr']],
}, total=False)

JobsJobroomJobDefaultParams = TypedDict('JobsJobroomJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsJobroomJobTextResponseParams = TypedDict('JobsJobroomJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsJobroomJobStreamParams = TypedDict('JobsJobroomJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsJobroomLocalitiesSuggestDefaultParams = TypedDict('JobsJobroomLocalitiesSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'size': NotRequired[int],
    'all_zip_codes': NotRequired[bool],
}, total=False)

JobsJobroomLocalitiesSuggestTextResponseParams = TypedDict('JobsJobroomLocalitiesSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'size': NotRequired[int],
    'all_zip_codes': NotRequired[bool],
}, total=False)

JobsJobroomLocalitiesSuggestStreamParams = TypedDict('JobsJobroomLocalitiesSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'size': NotRequired[int],
    'all_zip_codes': NotRequired[bool],
}, total=False)

JobsJobroomOccupationLabelsDefaultParams = TypedDict('JobsJobroomOccupationLabelsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['AVAM', 'BFS', 'CHISCO3', 'CHISCO5', 'X28']],
    'code': Required[str],
    'lang': NotRequired[Literal['de', 'fr', 'it', 'en']],
}, total=False)

JobsJobroomOccupationLabelsTextResponseParams = TypedDict('JobsJobroomOccupationLabelsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['AVAM', 'BFS', 'CHISCO3', 'CHISCO5', 'X28']],
    'code': Required[str],
    'lang': NotRequired[Literal['de', 'fr', 'it', 'en']],
}, total=False)

JobsJobroomOccupationLabelsStreamParams = TypedDict('JobsJobroomOccupationLabelsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['AVAM', 'BFS', 'CHISCO3', 'CHISCO5', 'X28']],
    'code': Required[str],
    'lang': NotRequired[Literal['de', 'fr', 'it', 'en']],
}, total=False)

JobsJobroomOccupationsSuggestDefaultParams = TypedDict('JobsJobroomOccupationsSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'types': NotRequired[list[Literal['AVAM', 'BFS', 'CHISCO3', 'CHISCO5', 'X28']]],
    'lang': NotRequired[Literal['de', 'fr', 'it', 'en']],
    'size': NotRequired[int],
}, total=False)

JobsJobroomOccupationsSuggestTextResponseParams = TypedDict('JobsJobroomOccupationsSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'types': NotRequired[list[Literal['AVAM', 'BFS', 'CHISCO3', 'CHISCO5', 'X28']]],
    'lang': NotRequired[Literal['de', 'fr', 'it', 'en']],
    'size': NotRequired[int],
}, total=False)

JobsJobroomOccupationsSuggestStreamParams = TypedDict('JobsJobroomOccupationsSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'types': NotRequired[list[Literal['AVAM', 'BFS', 'CHISCO3', 'CHISCO5', 'X28']]],
    'lang': NotRequired[Literal['de', 'fr', 'it', 'en']],
    'size': NotRequired[int],
}, total=False)

JobsJobroomSearchDefaultParams = TypedDict('JobsJobroomSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[list[str]],
    'occupation': NotRequired[list[str]],
    'canton': NotRequired[list[Literal['AG', 'AI', 'AR', 'BE', 'BL', 'BS', 'FR', 'GE', 'GL', 'GR', 'JU', 'LU', 'NE', 'NW', 'OW', 'SG', 'SH', 'SO', 'SZ', 'TG', 'TI', 'UR', 'VD', 'VS', 'ZG', 'ZH', 'FL']]],
    'company': NotRequired[str],
    'contract_type': NotRequired[Literal['permanent', 'temporary']],
    'workload_min': NotRequired[int],
    'workload_max': NotRequired[int],
    'online_since': NotRequired[int],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'distance': NotRequired[int],
    'sort': NotRequired[Literal['date_desc', 'date_asc', 'score']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsJobroomSearchTextResponseParams = TypedDict('JobsJobroomSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[list[str]],
    'occupation': NotRequired[list[str]],
    'canton': NotRequired[list[Literal['AG', 'AI', 'AR', 'BE', 'BL', 'BS', 'FR', 'GE', 'GL', 'GR', 'JU', 'LU', 'NE', 'NW', 'OW', 'SG', 'SH', 'SO', 'SZ', 'TG', 'TI', 'UR', 'VD', 'VS', 'ZG', 'ZH', 'FL']]],
    'company': NotRequired[str],
    'contract_type': NotRequired[Literal['permanent', 'temporary']],
    'workload_min': NotRequired[int],
    'workload_max': NotRequired[int],
    'online_since': NotRequired[int],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'distance': NotRequired[int],
    'sort': NotRequired[Literal['date_desc', 'date_asc', 'score']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsJobroomSearchStreamParams = TypedDict('JobsJobroomSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[list[str]],
    'occupation': NotRequired[list[str]],
    'canton': NotRequired[list[Literal['AG', 'AI', 'AR', 'BE', 'BL', 'BS', 'FR', 'GE', 'GL', 'GR', 'JU', 'LU', 'NE', 'NW', 'OW', 'SG', 'SH', 'SO', 'SZ', 'TG', 'TI', 'UR', 'VD', 'VS', 'ZG', 'ZH', 'FL']]],
    'company': NotRequired[str],
    'contract_type': NotRequired[Literal['permanent', 'temporary']],
    'workload_min': NotRequired[int],
    'workload_max': NotRequired[int],
    'online_since': NotRequired[int],
    'lat': NotRequired[float],
    'lon': NotRequired[float],
    'distance': NotRequired[int],
    'sort': NotRequired[Literal['date_desc', 'date_asc', 'score']],
    'page': NotRequired[int],
    'size': NotRequired[int],
}, total=False)

JobsJobroomSearchFiltersDefaultParams = TypedDict('JobsJobroomSearchFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsJobroomSearchFiltersTextResponseParams = TypedDict('JobsJobroomSearchFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsJobroomSearchFiltersStreamParams = TypedDict('JobsJobroomSearchFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsAshbyBoardDefaultParams = TypedDict('JobsAshbyBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'org': Required[str],
    'include_compensation': NotRequired[bool],
}, total=False)

JobsAshbyBoardTextResponseParams = TypedDict('JobsAshbyBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'org': Required[str],
    'include_compensation': NotRequired[bool],
}, total=False)

JobsAshbyBoardStreamParams = TypedDict('JobsAshbyBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'org': Required[str],
    'include_compensation': NotRequired[bool],
}, total=False)

JobsCompanySearchDefaultParams = TypedDict('JobsCompanySearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

JobsCompanySearchTextResponseParams = TypedDict('JobsCompanySearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

JobsCompanySearchStreamParams = TypedDict('JobsCompanySearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

JobsEightfoldBoardDefaultParams = TypedDict('JobsEightfoldBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tenant': Required[str],
    'domain': Required[str],
    'query': NotRequired[str],
    'location': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsEightfoldBoardTextResponseParams = TypedDict('JobsEightfoldBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tenant': Required[str],
    'domain': Required[str],
    'query': NotRequired[str],
    'location': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsEightfoldBoardStreamParams = TypedDict('JobsEightfoldBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tenant': Required[str],
    'domain': Required[str],
    'query': NotRequired[str],
    'location': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsEightfoldJobDefaultParams = TypedDict('JobsEightfoldJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tenant': Required[str],
    'domain': Required[str],
    'id': Required[str],
}, total=False)

JobsEightfoldJobTextResponseParams = TypedDict('JobsEightfoldJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tenant': Required[str],
    'domain': Required[str],
    'id': Required[str],
}, total=False)

JobsEightfoldJobStreamParams = TypedDict('JobsEightfoldJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tenant': Required[str],
    'domain': Required[str],
    'id': Required[str],
}, total=False)

JobsGemBoardDefaultParams = TypedDict('JobsGemBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
}, total=False)

JobsGemBoardTextResponseParams = TypedDict('JobsGemBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
}, total=False)

JobsGemBoardStreamParams = TypedDict('JobsGemBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
}, total=False)

JobsGreenhouseBoardDefaultParams = TypedDict('JobsGreenhouseBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'token': Required[str],
    'content': NotRequired[bool],
}, total=False)

JobsGreenhouseBoardTextResponseParams = TypedDict('JobsGreenhouseBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'token': Required[str],
    'content': NotRequired[bool],
}, total=False)

JobsGreenhouseBoardStreamParams = TypedDict('JobsGreenhouseBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'token': Required[str],
    'content': NotRequired[bool],
}, total=False)

JobsGreenhouseJobDefaultParams = TypedDict('JobsGreenhouseJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'token': Required[str],
    'id': Required[str],
}, total=False)

JobsGreenhouseJobTextResponseParams = TypedDict('JobsGreenhouseJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'token': Required[str],
    'id': Required[str],
}, total=False)

JobsGreenhouseJobStreamParams = TypedDict('JobsGreenhouseJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'token': Required[str],
    'id': Required[str],
}, total=False)

JobsGupyBoardDefaultParams = TypedDict('JobsGupyBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
}, total=False)

JobsGupyBoardTextResponseParams = TypedDict('JobsGupyBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
}, total=False)

JobsGupyBoardStreamParams = TypedDict('JobsGupyBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
}, total=False)

JobsGupyJobDefaultParams = TypedDict('JobsGupyJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsGupyJobTextResponseParams = TypedDict('JobsGupyJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsGupyJobStreamParams = TypedDict('JobsGupyJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsHiringSignalsDefaultParams = TypedDict('JobsHiringSignalsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'provider': Required[Literal['greenhouse', 'lever', 'ashby', 'workday', 'smartrecruiters', 'workable', 'recruitee', 'rippling', 'personio', 'teamtailor', 'oracle', 'ukg', 'icims', 'eightfold', 'gem', 'pinpoint']],
    'token': NotRequired[str],
    'company': NotRequired[str],
    'org': NotRequired[str],
    'tenant': NotRequired[str],
    'datacenter': NotRequired[str],
    'site': NotRequired[str],
    'host': NotRequired[str],
    'board': NotRequired[str],
    'domain': NotRequired[str],
}, total=False)

JobsHiringSignalsTextResponseParams = TypedDict('JobsHiringSignalsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'provider': Required[Literal['greenhouse', 'lever', 'ashby', 'workday', 'smartrecruiters', 'workable', 'recruitee', 'rippling', 'personio', 'teamtailor', 'oracle', 'ukg', 'icims', 'eightfold', 'gem', 'pinpoint']],
    'token': NotRequired[str],
    'company': NotRequired[str],
    'org': NotRequired[str],
    'tenant': NotRequired[str],
    'datacenter': NotRequired[str],
    'site': NotRequired[str],
    'host': NotRequired[str],
    'board': NotRequired[str],
    'domain': NotRequired[str],
}, total=False)

JobsHiringSignalsStreamParams = TypedDict('JobsHiringSignalsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'provider': Required[Literal['greenhouse', 'lever', 'ashby', 'workday', 'smartrecruiters', 'workable', 'recruitee', 'rippling', 'personio', 'teamtailor', 'oracle', 'ukg', 'icims', 'eightfold', 'gem', 'pinpoint']],
    'token': NotRequired[str],
    'company': NotRequired[str],
    'org': NotRequired[str],
    'tenant': NotRequired[str],
    'datacenter': NotRequired[str],
    'site': NotRequired[str],
    'host': NotRequired[str],
    'board': NotRequired[str],
    'domain': NotRequired[str],
}, total=False)

JobsIcimsBoardDefaultParams = TypedDict('JobsIcimsBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'domain': Required[str],
    'keywords': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsIcimsBoardTextResponseParams = TypedDict('JobsIcimsBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'domain': Required[str],
    'keywords': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsIcimsBoardStreamParams = TypedDict('JobsIcimsBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'domain': Required[str],
    'keywords': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsIcimsJobDefaultParams = TypedDict('JobsIcimsJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'domain': Required[str],
    'id': Required[str],
    'lang': NotRequired[str],
}, total=False)

JobsIcimsJobTextResponseParams = TypedDict('JobsIcimsJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'domain': Required[str],
    'id': Required[str],
    'lang': NotRequired[str],
}, total=False)

JobsIcimsJobStreamParams = TypedDict('JobsIcimsJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'domain': Required[str],
    'id': Required[str],
    'lang': NotRequired[str],
}, total=False)

JobsLeverPostingDefaultParams = TypedDict('JobsLeverPostingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsLeverPostingTextResponseParams = TypedDict('JobsLeverPostingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsLeverPostingStreamParams = TypedDict('JobsLeverPostingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsLeverPostingsDefaultParams = TypedDict('JobsLeverPostingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsLeverPostingsTextResponseParams = TypedDict('JobsLeverPostingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsLeverPostingsStreamParams = TypedDict('JobsLeverPostingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsOracleBoardDefaultParams = TypedDict('JobsOracleBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'host': Required[str],
    'site': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsOracleBoardTextResponseParams = TypedDict('JobsOracleBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'host': Required[str],
    'site': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsOracleBoardStreamParams = TypedDict('JobsOracleBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'host': Required[str],
    'site': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsOracleJobDefaultParams = TypedDict('JobsOracleJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'host': Required[str],
    'site': Required[str],
    'id': Required[str],
}, total=False)

JobsOracleJobTextResponseParams = TypedDict('JobsOracleJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'host': Required[str],
    'site': Required[str],
    'id': Required[str],
}, total=False)

JobsOracleJobStreamParams = TypedDict('JobsOracleJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'host': Required[str],
    'site': Required[str],
    'id': Required[str],
}, total=False)

JobsPersonioFeedDefaultParams = TypedDict('JobsPersonioFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsPersonioFeedTextResponseParams = TypedDict('JobsPersonioFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsPersonioFeedStreamParams = TypedDict('JobsPersonioFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsPhenomBoardDefaultParams = TypedDict('JobsPhenomBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'domain': Required[str],
    'keywords': NotRequired[str],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'sort': NotRequired[Literal['relevant', 'recent']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsPhenomBoardTextResponseParams = TypedDict('JobsPhenomBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'domain': Required[str],
    'keywords': NotRequired[str],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'sort': NotRequired[Literal['relevant', 'recent']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsPhenomBoardStreamParams = TypedDict('JobsPhenomBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'domain': Required[str],
    'keywords': NotRequired[str],
    'location': NotRequired[str],
    'category': NotRequired[str],
    'sort': NotRequired[Literal['relevant', 'recent']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsPhenomJobDefaultParams = TypedDict('JobsPhenomJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'domain': Required[str],
    'id': Required[str],
}, total=False)

JobsPhenomJobTextResponseParams = TypedDict('JobsPhenomJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'domain': Required[str],
    'id': Required[str],
}, total=False)

JobsPhenomJobStreamParams = TypedDict('JobsPhenomJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'domain': Required[str],
    'id': Required[str],
}, total=False)

JobsPinpointBoardDefaultParams = TypedDict('JobsPinpointBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
}, total=False)

JobsPinpointBoardTextResponseParams = TypedDict('JobsPinpointBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
}, total=False)

JobsPinpointBoardStreamParams = TypedDict('JobsPinpointBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
}, total=False)

JobsRecruiteeOfferDefaultParams = TypedDict('JobsRecruiteeOfferDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsRecruiteeOfferTextResponseParams = TypedDict('JobsRecruiteeOfferTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsRecruiteeOfferStreamParams = TypedDict('JobsRecruiteeOfferStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsRecruiteeOffersDefaultParams = TypedDict('JobsRecruiteeOffersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsRecruiteeOffersTextResponseParams = TypedDict('JobsRecruiteeOffersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsRecruiteeOffersStreamParams = TypedDict('JobsRecruiteeOffersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsRipplingBoardDefaultParams = TypedDict('JobsRipplingBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsRipplingBoardTextResponseParams = TypedDict('JobsRipplingBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsRipplingBoardStreamParams = TypedDict('JobsRipplingBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsRipplingJobDefaultParams = TypedDict('JobsRipplingJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsRipplingJobTextResponseParams = TypedDict('JobsRipplingJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsRipplingJobStreamParams = TypedDict('JobsRipplingJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsSmartrecruitersPostingDefaultParams = TypedDict('JobsSmartrecruitersPostingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsSmartrecruitersPostingTextResponseParams = TypedDict('JobsSmartrecruitersPostingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsSmartrecruitersPostingStreamParams = TypedDict('JobsSmartrecruitersPostingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsSmartrecruitersPostingsDefaultParams = TypedDict('JobsSmartrecruitersPostingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsSmartrecruitersPostingsTextResponseParams = TypedDict('JobsSmartrecruitersPostingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsSmartrecruitersPostingsStreamParams = TypedDict('JobsSmartrecruitersPostingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsTeamtailorJobsDefaultParams = TypedDict('JobsTeamtailorJobsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsTeamtailorJobsTextResponseParams = TypedDict('JobsTeamtailorJobsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsTeamtailorJobsStreamParams = TypedDict('JobsTeamtailorJobsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsUkgBoardDefaultParams = TypedDict('JobsUkgBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tenant': Required[str],
    'board': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsUkgBoardTextResponseParams = TypedDict('JobsUkgBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tenant': Required[str],
    'board': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsUkgBoardStreamParams = TypedDict('JobsUkgBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tenant': Required[str],
    'board': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsWorkablePostingDefaultParams = TypedDict('JobsWorkablePostingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsWorkablePostingTextResponseParams = TypedDict('JobsWorkablePostingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsWorkablePostingStreamParams = TypedDict('JobsWorkablePostingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'id': Required[str],
}, total=False)

JobsWorkablePostingsDefaultParams = TypedDict('JobsWorkablePostingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'company': Required[str],
    'search': NotRequired[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsWorkablePostingsTextResponseParams = TypedDict('JobsWorkablePostingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'company': Required[str],
    'search': NotRequired[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsWorkablePostingsStreamParams = TypedDict('JobsWorkablePostingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'company': Required[str],
    'search': NotRequired[str],
    'department': NotRequired[str],
    'location': NotRequired[str],
    'remote': NotRequired[bool],
}, total=False)

JobsWorkdayBoardDefaultParams = TypedDict('JobsWorkdayBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tenant': Required[str],
    'datacenter': Required[str],
    'site': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsWorkdayBoardTextResponseParams = TypedDict('JobsWorkdayBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tenant': Required[str],
    'datacenter': Required[str],
    'site': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsWorkdayBoardStreamParams = TypedDict('JobsWorkdayBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tenant': Required[str],
    'datacenter': Required[str],
    'site': Required[str],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

JobsWorkdayJobDefaultParams = TypedDict('JobsWorkdayJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tenant': Required[str],
    'datacenter': Required[str],
    'site': Required[str],
    'path': Required[str],
}, total=False)

JobsWorkdayJobTextResponseParams = TypedDict('JobsWorkdayJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tenant': Required[str],
    'datacenter': Required[str],
    'site': Required[str],
    'path': Required[str],
}, total=False)

JobsWorkdayJobStreamParams = TypedDict('JobsWorkdayJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tenant': Required[str],
    'datacenter': Required[str],
    'site': Required[str],
    'path': Required[str],
}, total=False)

JobsJobtechAdDefaultParams = TypedDict('JobsJobtechAdDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsJobtechAdTextResponseParams = TypedDict('JobsJobtechAdTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsJobtechAdStreamParams = TypedDict('JobsJobtechAdStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsJobtechCompleteDefaultParams = TypedDict('JobsJobtechCompleteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'qfields': NotRequired[list[Literal['occupation', 'skill', 'location', 'employer']]],
    'published_before': NotRequired[str],
    'published_after': NotRequired[str],
    'occupation_name': NotRequired[list[str]],
    'occupation_group': NotRequired[list[str]],
    'occupation_field': NotRequired[list[str]],
    'occupation_collection': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'language': NotRequired[list[str]],
    'worktime_extent': NotRequired[list[str]],
    'parttime_min': NotRequired[float],
    'parttime_max': NotRequired[float],
    'driving_license_required': NotRequired[bool],
    'driving_license': NotRequired[list[str]],
    'employment_type': NotRequired[list[str]],
    'experience': NotRequired[bool],
    'municipality': NotRequired[list[str]],
    'region': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'workplace_model': NotRequired[list[str]],
    'unspecified_sweden_workplace': NotRequired[bool],
    'abroad': NotRequired[bool],
    'remote': NotRequired[bool],
    'open_for_all': NotRequired[bool],
    'trainee': NotRequired[bool],
    'larling': NotRequired[bool],
    'franchise': NotRequired[bool],
    'hire_work_place': NotRequired[bool],
    'position': NotRequired[list[str]],
    'position_radius': NotRequired[list[str]],
    'employer': NotRequired[list[str]],
    'duration': NotRequired[list[str]],
    'label': NotRequired[list[str]],
    'freetext_bool_method': NotRequired[Literal['and', 'or']],
    'disable_smart_freetext': NotRequired[bool],
    'enable_false_negative': NotRequired[bool],
    'limit': NotRequired[int],
    'contextual': NotRequired[bool],
}, total=False)

JobsJobtechCompleteTextResponseParams = TypedDict('JobsJobtechCompleteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'qfields': NotRequired[list[Literal['occupation', 'skill', 'location', 'employer']]],
    'published_before': NotRequired[str],
    'published_after': NotRequired[str],
    'occupation_name': NotRequired[list[str]],
    'occupation_group': NotRequired[list[str]],
    'occupation_field': NotRequired[list[str]],
    'occupation_collection': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'language': NotRequired[list[str]],
    'worktime_extent': NotRequired[list[str]],
    'parttime_min': NotRequired[float],
    'parttime_max': NotRequired[float],
    'driving_license_required': NotRequired[bool],
    'driving_license': NotRequired[list[str]],
    'employment_type': NotRequired[list[str]],
    'experience': NotRequired[bool],
    'municipality': NotRequired[list[str]],
    'region': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'workplace_model': NotRequired[list[str]],
    'unspecified_sweden_workplace': NotRequired[bool],
    'abroad': NotRequired[bool],
    'remote': NotRequired[bool],
    'open_for_all': NotRequired[bool],
    'trainee': NotRequired[bool],
    'larling': NotRequired[bool],
    'franchise': NotRequired[bool],
    'hire_work_place': NotRequired[bool],
    'position': NotRequired[list[str]],
    'position_radius': NotRequired[list[str]],
    'employer': NotRequired[list[str]],
    'duration': NotRequired[list[str]],
    'label': NotRequired[list[str]],
    'freetext_bool_method': NotRequired[Literal['and', 'or']],
    'disable_smart_freetext': NotRequired[bool],
    'enable_false_negative': NotRequired[bool],
    'limit': NotRequired[int],
    'contextual': NotRequired[bool],
}, total=False)

JobsJobtechCompleteStreamParams = TypedDict('JobsJobtechCompleteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'qfields': NotRequired[list[Literal['occupation', 'skill', 'location', 'employer']]],
    'published_before': NotRequired[str],
    'published_after': NotRequired[str],
    'occupation_name': NotRequired[list[str]],
    'occupation_group': NotRequired[list[str]],
    'occupation_field': NotRequired[list[str]],
    'occupation_collection': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'language': NotRequired[list[str]],
    'worktime_extent': NotRequired[list[str]],
    'parttime_min': NotRequired[float],
    'parttime_max': NotRequired[float],
    'driving_license_required': NotRequired[bool],
    'driving_license': NotRequired[list[str]],
    'employment_type': NotRequired[list[str]],
    'experience': NotRequired[bool],
    'municipality': NotRequired[list[str]],
    'region': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'workplace_model': NotRequired[list[str]],
    'unspecified_sweden_workplace': NotRequired[bool],
    'abroad': NotRequired[bool],
    'remote': NotRequired[bool],
    'open_for_all': NotRequired[bool],
    'trainee': NotRequired[bool],
    'larling': NotRequired[bool],
    'franchise': NotRequired[bool],
    'hire_work_place': NotRequired[bool],
    'position': NotRequired[list[str]],
    'position_radius': NotRequired[list[str]],
    'employer': NotRequired[list[str]],
    'duration': NotRequired[list[str]],
    'label': NotRequired[list[str]],
    'freetext_bool_method': NotRequired[Literal['and', 'or']],
    'disable_smart_freetext': NotRequired[bool],
    'enable_false_negative': NotRequired[bool],
    'limit': NotRequired[int],
    'contextual': NotRequired[bool],
}, total=False)

JobsJobtechSearchDefaultParams = TypedDict('JobsJobtechSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'qfields': NotRequired[list[Literal['occupation', 'skill', 'location', 'employer']]],
    'published_before': NotRequired[str],
    'published_after': NotRequired[str],
    'occupation_name': NotRequired[list[str]],
    'occupation_group': NotRequired[list[str]],
    'occupation_field': NotRequired[list[str]],
    'occupation_collection': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'language': NotRequired[list[str]],
    'worktime_extent': NotRequired[list[str]],
    'parttime_min': NotRequired[float],
    'parttime_max': NotRequired[float],
    'driving_license_required': NotRequired[bool],
    'driving_license': NotRequired[list[str]],
    'employment_type': NotRequired[list[str]],
    'experience': NotRequired[bool],
    'municipality': NotRequired[list[str]],
    'region': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'workplace_model': NotRequired[list[str]],
    'unspecified_sweden_workplace': NotRequired[bool],
    'abroad': NotRequired[bool],
    'remote': NotRequired[bool],
    'open_for_all': NotRequired[bool],
    'trainee': NotRequired[bool],
    'larling': NotRequired[bool],
    'franchise': NotRequired[bool],
    'hire_work_place': NotRequired[bool],
    'position': NotRequired[list[str]],
    'position_radius': NotRequired[list[str]],
    'employer': NotRequired[list[str]],
    'duration': NotRequired[list[str]],
    'label': NotRequired[list[str]],
    'freetext_bool_method': NotRequired[Literal['and', 'or']],
    'disable_smart_freetext': NotRequired[bool],
    'enable_false_negative': NotRequired[bool],
    'relevance_threshold': NotRequired[float],
    'resdet': NotRequired[Literal['full', 'brief']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'pubdate-desc', 'pubdate-asc', 'applydate-desc', 'applydate-asc', 'updated', 'id']],
    'stats': NotRequired[list[Literal['occupation-name', 'occupation-group', 'occupation-field', 'country', 'municipality', 'region']]],
    'stats_limit': NotRequired[int],
}, total=False)

JobsJobtechSearchTextResponseParams = TypedDict('JobsJobtechSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'qfields': NotRequired[list[Literal['occupation', 'skill', 'location', 'employer']]],
    'published_before': NotRequired[str],
    'published_after': NotRequired[str],
    'occupation_name': NotRequired[list[str]],
    'occupation_group': NotRequired[list[str]],
    'occupation_field': NotRequired[list[str]],
    'occupation_collection': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'language': NotRequired[list[str]],
    'worktime_extent': NotRequired[list[str]],
    'parttime_min': NotRequired[float],
    'parttime_max': NotRequired[float],
    'driving_license_required': NotRequired[bool],
    'driving_license': NotRequired[list[str]],
    'employment_type': NotRequired[list[str]],
    'experience': NotRequired[bool],
    'municipality': NotRequired[list[str]],
    'region': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'workplace_model': NotRequired[list[str]],
    'unspecified_sweden_workplace': NotRequired[bool],
    'abroad': NotRequired[bool],
    'remote': NotRequired[bool],
    'open_for_all': NotRequired[bool],
    'trainee': NotRequired[bool],
    'larling': NotRequired[bool],
    'franchise': NotRequired[bool],
    'hire_work_place': NotRequired[bool],
    'position': NotRequired[list[str]],
    'position_radius': NotRequired[list[str]],
    'employer': NotRequired[list[str]],
    'duration': NotRequired[list[str]],
    'label': NotRequired[list[str]],
    'freetext_bool_method': NotRequired[Literal['and', 'or']],
    'disable_smart_freetext': NotRequired[bool],
    'enable_false_negative': NotRequired[bool],
    'relevance_threshold': NotRequired[float],
    'resdet': NotRequired[Literal['full', 'brief']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'pubdate-desc', 'pubdate-asc', 'applydate-desc', 'applydate-asc', 'updated', 'id']],
    'stats': NotRequired[list[Literal['occupation-name', 'occupation-group', 'occupation-field', 'country', 'municipality', 'region']]],
    'stats_limit': NotRequired[int],
}, total=False)

JobsJobtechSearchStreamParams = TypedDict('JobsJobtechSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'qfields': NotRequired[list[Literal['occupation', 'skill', 'location', 'employer']]],
    'published_before': NotRequired[str],
    'published_after': NotRequired[str],
    'occupation_name': NotRequired[list[str]],
    'occupation_group': NotRequired[list[str]],
    'occupation_field': NotRequired[list[str]],
    'occupation_collection': NotRequired[list[str]],
    'skill': NotRequired[list[str]],
    'language': NotRequired[list[str]],
    'worktime_extent': NotRequired[list[str]],
    'parttime_min': NotRequired[float],
    'parttime_max': NotRequired[float],
    'driving_license_required': NotRequired[bool],
    'driving_license': NotRequired[list[str]],
    'employment_type': NotRequired[list[str]],
    'experience': NotRequired[bool],
    'municipality': NotRequired[list[str]],
    'region': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'workplace_model': NotRequired[list[str]],
    'unspecified_sweden_workplace': NotRequired[bool],
    'abroad': NotRequired[bool],
    'remote': NotRequired[bool],
    'open_for_all': NotRequired[bool],
    'trainee': NotRequired[bool],
    'larling': NotRequired[bool],
    'franchise': NotRequired[bool],
    'hire_work_place': NotRequired[bool],
    'position': NotRequired[list[str]],
    'position_radius': NotRequired[list[str]],
    'employer': NotRequired[list[str]],
    'duration': NotRequired[list[str]],
    'label': NotRequired[list[str]],
    'freetext_bool_method': NotRequired[Literal['and', 'or']],
    'disable_smart_freetext': NotRequired[bool],
    'enable_false_negative': NotRequired[bool],
    'relevance_threshold': NotRequired[float],
    'resdet': NotRequired[Literal['full', 'brief']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'pubdate-desc', 'pubdate-asc', 'applydate-desc', 'applydate-asc', 'updated', 'id']],
    'stats': NotRequired[list[Literal['occupation-name', 'occupation-group', 'occupation-field', 'country', 'municipality', 'region']]],
    'stats_limit': NotRequired[int],
}, total=False)

JobsJobtechTaxonomyAutocompleteDefaultParams = TypedDict('JobsJobtechTaxonomyAutocompleteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'type': NotRequired[list[str]],
    'related_ids': NotRequired[list[str]],
    'relation': NotRequired[Literal['broad-match', 'broader', 'close-match', 'essential', 'essential-for', 'exact-match', 'narrow-match', 'narrower', 'optional', 'optional-for', 'possible-combination', 'related', 'substitutability', 'substitutability-from', 'substitutability-to', 'substituted-by', 'unlikely-combination']],
    'search_type': NotRequired[Literal['contains', 'starts-with']],
    'include_deprecated': NotRequired[bool],
    'version': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsJobtechTaxonomyAutocompleteTextResponseParams = TypedDict('JobsJobtechTaxonomyAutocompleteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'type': NotRequired[list[str]],
    'related_ids': NotRequired[list[str]],
    'relation': NotRequired[Literal['broad-match', 'broader', 'close-match', 'essential', 'essential-for', 'exact-match', 'narrow-match', 'narrower', 'optional', 'optional-for', 'possible-combination', 'related', 'substitutability', 'substitutability-from', 'substitutability-to', 'substituted-by', 'unlikely-combination']],
    'search_type': NotRequired[Literal['contains', 'starts-with']],
    'include_deprecated': NotRequired[bool],
    'version': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsJobtechTaxonomyAutocompleteStreamParams = TypedDict('JobsJobtechTaxonomyAutocompleteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'type': NotRequired[list[str]],
    'related_ids': NotRequired[list[str]],
    'relation': NotRequired[Literal['broad-match', 'broader', 'close-match', 'essential', 'essential-for', 'exact-match', 'narrow-match', 'narrower', 'optional', 'optional-for', 'possible-combination', 'related', 'substitutability', 'substitutability-from', 'substitutability-to', 'substituted-by', 'unlikely-combination']],
    'search_type': NotRequired[Literal['contains', 'starts-with']],
    'include_deprecated': NotRequired[bool],
    'version': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsJobtechTaxonomyConceptsDefaultParams = TypedDict('JobsJobtechTaxonomyConceptsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[list[str]],
    'id': NotRequired[str],
    'preferred_label': NotRequired[str],
    'related_ids': NotRequired[list[str]],
    'relation': NotRequired[Literal['broad-match', 'broader', 'close-match', 'essential', 'essential-for', 'exact-match', 'narrow-match', 'narrower', 'optional', 'optional-for', 'possible-combination', 'related', 'substitutability', 'substitutability-from', 'substitutability-to', 'substituted-by', 'unlikely-combination']],
    'deprecated': NotRequired[bool],
    'include_deprecated': NotRequired[bool],
    'include_legacy_information': NotRequired[bool],
    'version': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsJobtechTaxonomyConceptsTextResponseParams = TypedDict('JobsJobtechTaxonomyConceptsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[list[str]],
    'id': NotRequired[str],
    'preferred_label': NotRequired[str],
    'related_ids': NotRequired[list[str]],
    'relation': NotRequired[Literal['broad-match', 'broader', 'close-match', 'essential', 'essential-for', 'exact-match', 'narrow-match', 'narrower', 'optional', 'optional-for', 'possible-combination', 'related', 'substitutability', 'substitutability-from', 'substitutability-to', 'substituted-by', 'unlikely-combination']],
    'deprecated': NotRequired[bool],
    'include_deprecated': NotRequired[bool],
    'include_legacy_information': NotRequired[bool],
    'version': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsJobtechTaxonomyConceptsStreamParams = TypedDict('JobsJobtechTaxonomyConceptsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[list[str]],
    'id': NotRequired[str],
    'preferred_label': NotRequired[str],
    'related_ids': NotRequired[list[str]],
    'relation': NotRequired[Literal['broad-match', 'broader', 'close-match', 'essential', 'essential-for', 'exact-match', 'narrow-match', 'narrower', 'optional', 'optional-for', 'possible-combination', 'related', 'substitutability', 'substitutability-from', 'substitutability-to', 'substituted-by', 'unlikely-combination']],
    'deprecated': NotRequired[bool],
    'include_deprecated': NotRequired[bool],
    'include_legacy_information': NotRequired[bool],
    'version': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsJobtechTaxonomyTypesDefaultParams = TypedDict('JobsJobtechTaxonomyTypesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'version': NotRequired[str],
}, total=False)

JobsJobtechTaxonomyTypesTextResponseParams = TypedDict('JobsJobtechTaxonomyTypesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'version': NotRequired[str],
}, total=False)

JobsJobtechTaxonomyTypesStreamParams = TypedDict('JobsJobtechTaxonomyTypesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'version': NotRequired[str],
}, total=False)

JobsJobtechTaxonomyVersionsDefaultParams = TypedDict('JobsJobtechTaxonomyVersionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsJobtechTaxonomyVersionsTextResponseParams = TypedDict('JobsJobtechTaxonomyVersionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsJobtechTaxonomyVersionsStreamParams = TypedDict('JobsJobtechTaxonomyVersionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsKarirhubCodesDefaultParams = TypedDict('JobsKarirhubCodesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'list': Required[Literal['job_types', 'educations', 'job_functions', 'industries', 'provinces', 'cities', 'disabilities', 'platforms', 'physicals']],
    'keyword': NotRequired[str],
}, total=False)

JobsKarirhubCodesTextResponseParams = TypedDict('JobsKarirhubCodesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'list': Required[Literal['job_types', 'educations', 'job_functions', 'industries', 'provinces', 'cities', 'disabilities', 'platforms', 'physicals']],
    'keyword': NotRequired[str],
}, total=False)

JobsKarirhubCodesStreamParams = TypedDict('JobsKarirhubCodesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'list': Required[Literal['job_types', 'educations', 'job_functions', 'industries', 'provinces', 'cities', 'disabilities', 'platforms', 'physicals']],
    'keyword': NotRequired[str],
}, total=False)

JobsKarirhubSearchDefaultParams = TypedDict('JobsKarirhubSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': NotRequired[str],
    'provinces': NotRequired[str],
    'cities': NotRequired[str],
    'job_types': NotRequired[str],
    'educations': NotRequired[str],
    'industries': NotRequired[str],
    'job_functions': NotRequired[str],
    'skills': NotRequired[str],
    'physicals': NotRequired[str],
    'disabilities': NotRequired[str],
    'platforms': NotRequired[str],
    'platform_type': NotRequired[Literal['internal', 'external']],
    'employers': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsKarirhubSearchTextResponseParams = TypedDict('JobsKarirhubSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': NotRequired[str],
    'provinces': NotRequired[str],
    'cities': NotRequired[str],
    'job_types': NotRequired[str],
    'educations': NotRequired[str],
    'industries': NotRequired[str],
    'job_functions': NotRequired[str],
    'skills': NotRequired[str],
    'physicals': NotRequired[str],
    'disabilities': NotRequired[str],
    'platforms': NotRequired[str],
    'platform_type': NotRequired[Literal['internal', 'external']],
    'employers': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsKarirhubSearchStreamParams = TypedDict('JobsKarirhubSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': NotRequired[str],
    'provinces': NotRequired[str],
    'cities': NotRequired[str],
    'job_types': NotRequired[str],
    'educations': NotRequired[str],
    'industries': NotRequired[str],
    'job_functions': NotRequired[str],
    'skills': NotRequired[str],
    'physicals': NotRequired[str],
    'disabilities': NotRequired[str],
    'platforms': NotRequired[str],
    'platform_type': NotRequired[Literal['internal', 'external']],
    'employers': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsKarirhubSkillsDefaultParams = TypedDict('JobsKarirhubSkillsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsKarirhubSkillsTextResponseParams = TypedDict('JobsKarirhubSkillsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsKarirhubSkillsStreamParams = TypedDict('JobsKarirhubSkillsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsKarirhubVacancyDefaultParams = TypedDict('JobsKarirhubVacancyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsKarirhubVacancyTextResponseParams = TypedDict('JobsKarirhubVacancyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsKarirhubVacancyStreamParams = TypedDict('JobsKarirhubVacancyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsMetaJobsJobDefaultParams = TypedDict('JobsMetaJobsJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsMetaJobsJobTextResponseParams = TypedDict('JobsMetaJobsJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsMetaJobsJobStreamParams = TypedDict('JobsMetaJobsJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsMetaJobsListDefaultParams = TypedDict('JobsMetaJobsListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsMetaJobsListTextResponseParams = TypedDict('JobsMetaJobsListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsMetaJobsListStreamParams = TypedDict('JobsMetaJobsListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsMetaJobsSearchDefaultParams = TypedDict('JobsMetaJobsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'teams': NotRequired[list[str]],
    'roles': NotRequired[list[str]],
    'offices': NotRequired[list[str]],
    'is_remote_only': NotRequired[bool],
    'sort_by_new': NotRequired[bool],
    'results_per_page': NotRequired[Literal['all', 'five', 'ten']],
}, total=False)

JobsMetaJobsSearchTextResponseParams = TypedDict('JobsMetaJobsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'teams': NotRequired[list[str]],
    'roles': NotRequired[list[str]],
    'offices': NotRequired[list[str]],
    'is_remote_only': NotRequired[bool],
    'sort_by_new': NotRequired[bool],
    'results_per_page': NotRequired[Literal['all', 'five', 'ten']],
}, total=False)

JobsMetaJobsSearchStreamParams = TypedDict('JobsMetaJobsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'teams': NotRequired[list[str]],
    'roles': NotRequired[list[str]],
    'offices': NotRequired[list[str]],
    'is_remote_only': NotRequired[bool],
    'sort_by_new': NotRequired[bool],
    'results_per_page': NotRequired[Literal['all', 'five', 'ten']],
}, total=False)

JobsMpsvCodelistsDefaultParams = TypedDict('JobsMpsvCodelistsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'name': NotRequired[Literal['DobaZavazku', 'Dovednost', 'Jazyk', 'OborCinnostiProVm', 'PracovnePravniVztah', 'ProfeseCzIsco', 'Smennost', 'StavVolnehoMista', 'TypMistaVykonuPrace', 'TypMzdy', 'TypStavebnihoObjektu', 'UrovenZnalostiJazyka', 'Uvazek', 'Vhodnost', 'VhodnostProTypZamestnance', 'VyhodyVolnehoMista', 'VzdelaniDetailniKategorie', 'VzdelaniKkov', 'VzdelaniRozsireneKategorie', 'ZverejnovatVpm']],
}, total=False)

JobsMpsvCodelistsTextResponseParams = TypedDict('JobsMpsvCodelistsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'name': NotRequired[Literal['DobaZavazku', 'Dovednost', 'Jazyk', 'OborCinnostiProVm', 'PracovnePravniVztah', 'ProfeseCzIsco', 'Smennost', 'StavVolnehoMista', 'TypMistaVykonuPrace', 'TypMzdy', 'TypStavebnihoObjektu', 'UrovenZnalostiJazyka', 'Uvazek', 'Vhodnost', 'VhodnostProTypZamestnance', 'VyhodyVolnehoMista', 'VzdelaniDetailniKategorie', 'VzdelaniKkov', 'VzdelaniRozsireneKategorie', 'ZverejnovatVpm']],
}, total=False)

JobsMpsvCodelistsStreamParams = TypedDict('JobsMpsvCodelistsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'name': NotRequired[Literal['DobaZavazku', 'Dovednost', 'Jazyk', 'OborCinnostiProVm', 'PracovnePravniVztah', 'ProfeseCzIsco', 'Smennost', 'StavVolnehoMista', 'TypMistaVykonuPrace', 'TypMzdy', 'TypStavebnihoObjektu', 'UrovenZnalostiJazyka', 'Uvazek', 'Vhodnost', 'VhodnostProTypZamestnance', 'VyhodyVolnehoMista', 'VzdelaniDetailniKategorie', 'VzdelaniKkov', 'VzdelaniRozsireneKategorie', 'ZverejnovatVpm']],
}, total=False)

JobsMpsvDistrictsDefaultParams = TypedDict('JobsMpsvDistrictsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region_id': NotRequired[int],
}, total=False)

JobsMpsvDistrictsTextResponseParams = TypedDict('JobsMpsvDistrictsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region_id': NotRequired[int],
}, total=False)

JobsMpsvDistrictsStreamParams = TypedDict('JobsMpsvDistrictsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region_id': NotRequired[int],
}, total=False)

JobsMpsvJobDefaultParams = TypedDict('JobsMpsvJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsMpsvJobTextResponseParams = TypedDict('JobsMpsvJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsMpsvJobStreamParams = TypedDict('JobsMpsvJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsMpsvMunicipalitiesDefaultParams = TypedDict('JobsMpsvMunicipalitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'district_id': Required[int],
}, total=False)

JobsMpsvMunicipalitiesTextResponseParams = TypedDict('JobsMpsvMunicipalitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'district_id': Required[int],
}, total=False)

JobsMpsvMunicipalitiesStreamParams = TypedDict('JobsMpsvMunicipalitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'district_id': Required[int],
}, total=False)

JobsMpsvRegionsDefaultParams = TypedDict('JobsMpsvRegionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsMpsvRegionsTextResponseParams = TypedDict('JobsMpsvRegionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsMpsvRegionsStreamParams = TypedDict('JobsMpsvRegionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsMpsvSearchDefaultParams = TypedDict('JobsMpsvSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'profession': NotRequired[str],
    'employer': NotRequired[str],
    'ico': NotRequired[str],
    'reference_number': NotRequired[str],
    'region_id': NotRequired[int],
    'district_ids': NotRequired[str],
    'municipality_code': NotRequired[str],
    'include_unspecified_address': NotRequired[bool],
    'field_id': NotRequired[int],
    'cz_isco_ids': NotRequired[str],
    'language_id': NotRequired[int],
    'language_level_id': NotRequired[int],
    'education_ids': NotRequired[str],
    'min_wage': NotRequired[int],
    'wage_type_id': NotRequired[int],
    'employment_relation_ids': NotRequired[str],
    'shift_ids': NotRequired[str],
    'suitable_for_ids': NotRequired[str],
    'low_vision_suitability_ids': NotRequired[str],
    'blind_suitability_ids': NotRequired[str],
    'benefit_ids': NotRequired[str],
    'changed_within_days': NotRequired[int],
    'long_term_unfilled': NotRequired[bool],
    'non_eu_foreigners': NotRequired[bool],
    'employee_card': NotRequired[bool],
    'blue_card': NotRequired[bool],
    'asylum': NotRequired[bool],
    'qualified_employee': NotRequired[bool],
    'extraordinary_visa': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'profession', 'education']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsMpsvSearchTextResponseParams = TypedDict('JobsMpsvSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'profession': NotRequired[str],
    'employer': NotRequired[str],
    'ico': NotRequired[str],
    'reference_number': NotRequired[str],
    'region_id': NotRequired[int],
    'district_ids': NotRequired[str],
    'municipality_code': NotRequired[str],
    'include_unspecified_address': NotRequired[bool],
    'field_id': NotRequired[int],
    'cz_isco_ids': NotRequired[str],
    'language_id': NotRequired[int],
    'language_level_id': NotRequired[int],
    'education_ids': NotRequired[str],
    'min_wage': NotRequired[int],
    'wage_type_id': NotRequired[int],
    'employment_relation_ids': NotRequired[str],
    'shift_ids': NotRequired[str],
    'suitable_for_ids': NotRequired[str],
    'low_vision_suitability_ids': NotRequired[str],
    'blind_suitability_ids': NotRequired[str],
    'benefit_ids': NotRequired[str],
    'changed_within_days': NotRequired[int],
    'long_term_unfilled': NotRequired[bool],
    'non_eu_foreigners': NotRequired[bool],
    'employee_card': NotRequired[bool],
    'blue_card': NotRequired[bool],
    'asylum': NotRequired[bool],
    'qualified_employee': NotRequired[bool],
    'extraordinary_visa': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'profession', 'education']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsMpsvSearchStreamParams = TypedDict('JobsMpsvSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'profession': NotRequired[str],
    'employer': NotRequired[str],
    'ico': NotRequired[str],
    'reference_number': NotRequired[str],
    'region_id': NotRequired[int],
    'district_ids': NotRequired[str],
    'municipality_code': NotRequired[str],
    'include_unspecified_address': NotRequired[bool],
    'field_id': NotRequired[int],
    'cz_isco_ids': NotRequired[str],
    'language_id': NotRequired[int],
    'language_level_id': NotRequired[int],
    'education_ids': NotRequired[str],
    'min_wage': NotRequired[int],
    'wage_type_id': NotRequired[int],
    'employment_relation_ids': NotRequired[str],
    'shift_ids': NotRequired[str],
    'suitable_for_ids': NotRequired[str],
    'low_vision_suitability_ids': NotRequired[str],
    'blind_suitability_ids': NotRequired[str],
    'benefit_ids': NotRequired[str],
    'changed_within_days': NotRequired[int],
    'long_term_unfilled': NotRequired[bool],
    'non_eu_foreigners': NotRequired[bool],
    'employee_card': NotRequired[bool],
    'blue_card': NotRequired[bool],
    'asylum': NotRequired[bool],
    'qualified_employee': NotRequired[bool],
    'extraordinary_visa': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'profession', 'education']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsMycareersfutureCompaniesSearchDefaultParams = TypedDict('JobsMycareersfutureCompaniesSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureCompaniesSearchTextResponseParams = TypedDict('JobsMycareersfutureCompaniesSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureCompaniesSearchStreamParams = TypedDict('JobsMycareersfutureCompaniesSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureCompanyDefaultParams = TypedDict('JobsMycareersfutureCompanyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'uen': Required[str],
}, total=False)

JobsMycareersfutureCompanyTextResponseParams = TypedDict('JobsMycareersfutureCompanyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'uen': Required[str],
}, total=False)

JobsMycareersfutureCompanyStreamParams = TypedDict('JobsMycareersfutureCompanyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'uen': Required[str],
}, total=False)

JobsMycareersfutureCompanyJobsDefaultParams = TypedDict('JobsMycareersfutureCompanyJobsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'uen': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureCompanyJobsTextResponseParams = TypedDict('JobsMycareersfutureCompanyJobsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'uen': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureCompanyJobsStreamParams = TypedDict('JobsMycareersfutureCompanyJobsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'uen': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureJobDefaultParams = TypedDict('JobsMycareersfutureJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'uuid': Required[str],
    'lang': NotRequired[Literal['zh-Hans', 'ms', 'ta']],
}, total=False)

JobsMycareersfutureJobTextResponseParams = TypedDict('JobsMycareersfutureJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'uuid': Required[str],
    'lang': NotRequired[Literal['zh-Hans', 'ms', 'ta']],
}, total=False)

JobsMycareersfutureJobStreamParams = TypedDict('JobsMycareersfutureJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'uuid': Required[str],
    'lang': NotRequired[Literal['zh-Hans', 'ms', 'ta']],
}, total=False)

JobsMycareersfutureJobTitlesSuggestDefaultParams = TypedDict('JobsMycareersfutureJobTitlesSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

JobsMycareersfutureJobTitlesSuggestTextResponseParams = TypedDict('JobsMycareersfutureJobTitlesSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

JobsMycareersfutureJobTitlesSuggestStreamParams = TypedDict('JobsMycareersfutureJobTitlesSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

JobsMycareersfutureSearchDefaultParams = TypedDict('JobsMycareersfutureSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'salary': NotRequired[int],
    'category': NotRequired[list[str]],
    'employment_type': NotRequired[list[Literal['Permanent', 'Full Time', 'Part Time', 'Contract', 'Flexi-work', 'Temporary', 'Freelance', 'Internship/Attachment']]],
    'position_level': NotRequired[list[Literal['Senior Management', 'Middle Management', 'Manager', 'Professional', 'Senior Executive', 'Executive', 'Junior Executive', 'Non-executive', 'Fresh/entry level']]],
    'district_id': NotRequired[list[str]],
    'scheme_id': NotRequired[list[Literal['1', '2', '3', '4', '5', '6', '7', '8']]],
    'flexible_work_arrangement': NotRequired[list[Literal['1', '2', '3', '4', '5', '6']]],
    'posting_company': NotRequired[list[Literal['direct', 'third_party']]],
    'responsive_employer': NotRequired[bool],
    'sort': NotRequired[Literal['relevancy', 'date', 'salary']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureSearchTextResponseParams = TypedDict('JobsMycareersfutureSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'salary': NotRequired[int],
    'category': NotRequired[list[str]],
    'employment_type': NotRequired[list[Literal['Permanent', 'Full Time', 'Part Time', 'Contract', 'Flexi-work', 'Temporary', 'Freelance', 'Internship/Attachment']]],
    'position_level': NotRequired[list[Literal['Senior Management', 'Middle Management', 'Manager', 'Professional', 'Senior Executive', 'Executive', 'Junior Executive', 'Non-executive', 'Fresh/entry level']]],
    'district_id': NotRequired[list[str]],
    'scheme_id': NotRequired[list[Literal['1', '2', '3', '4', '5', '6', '7', '8']]],
    'flexible_work_arrangement': NotRequired[list[Literal['1', '2', '3', '4', '5', '6']]],
    'posting_company': NotRequired[list[Literal['direct', 'third_party']]],
    'responsive_employer': NotRequired[bool],
    'sort': NotRequired[Literal['relevancy', 'date', 'salary']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureSearchStreamParams = TypedDict('JobsMycareersfutureSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'salary': NotRequired[int],
    'category': NotRequired[list[str]],
    'employment_type': NotRequired[list[Literal['Permanent', 'Full Time', 'Part Time', 'Contract', 'Flexi-work', 'Temporary', 'Freelance', 'Internship/Attachment']]],
    'position_level': NotRequired[list[Literal['Senior Management', 'Middle Management', 'Manager', 'Professional', 'Senior Executive', 'Executive', 'Junior Executive', 'Non-executive', 'Fresh/entry level']]],
    'district_id': NotRequired[list[str]],
    'scheme_id': NotRequired[list[Literal['1', '2', '3', '4', '5', '6', '7', '8']]],
    'flexible_work_arrangement': NotRequired[list[Literal['1', '2', '3', '4', '5', '6']]],
    'posting_company': NotRequired[list[Literal['direct', 'third_party']]],
    'responsive_employer': NotRequired[bool],
    'sort': NotRequired[Literal['relevancy', 'date', 'salary']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

JobsMycareersfutureSearchFiltersDefaultParams = TypedDict('JobsMycareersfutureSearchFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsMycareersfutureSearchFiltersTextResponseParams = TypedDict('JobsMycareersfutureSearchFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsMycareersfutureSearchFiltersStreamParams = TypedDict('JobsMycareersfutureSearchFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsMycareersfutureSkillsSuggestDefaultParams = TypedDict('JobsMycareersfutureSkillsSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

JobsMycareersfutureSkillsSuggestTextResponseParams = TypedDict('JobsMycareersfutureSkillsSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

JobsMycareersfutureSkillsSuggestStreamParams = TypedDict('JobsMycareersfutureSkillsSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

JobsMymsdFiltersDefaultParams = TypedDict('JobsMymsdFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsMymsdFiltersTextResponseParams = TypedDict('JobsMymsdFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsMymsdFiltersStreamParams = TypedDict('JobsMymsdFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsMymsdJobDefaultParams = TypedDict('JobsMymsdJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsMymsdJobTextResponseParams = TypedDict('JobsMymsdJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsMymsdJobStreamParams = TypedDict('JobsMymsdJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsMymsdLocationsDefaultParams = TypedDict('JobsMymsdLocationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'mode': NotRequired[Literal['startswith', 'contains']],
    'limit': NotRequired[int],
}, total=False)

JobsMymsdLocationsTextResponseParams = TypedDict('JobsMymsdLocationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'mode': NotRequired[Literal['startswith', 'contains']],
    'limit': NotRequired[int],
}, total=False)

JobsMymsdLocationsStreamParams = TypedDict('JobsMymsdLocationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'mode': NotRequired[Literal['startswith', 'contains']],
    'limit': NotRequired[int],
}, total=False)

JobsMymsdSearchDefaultParams = TypedDict('JobsMymsdSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'occupation_groups': NotRequired[str],
    'regions': NotRequired[str],
    'districts': NotRequired[str],
}, total=False)

JobsMymsdSearchTextResponseParams = TypedDict('JobsMymsdSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'occupation_groups': NotRequired[str],
    'regions': NotRequired[str],
    'districts': NotRequired[str],
}, total=False)

JobsMymsdSearchStreamParams = TypedDict('JobsMymsdSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'occupation_groups': NotRequired[str],
    'regions': NotRequired[str],
    'districts': NotRequired[str],
}, total=False)

JobsNcsFiltersDefaultParams = TypedDict('JobsNcsFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsNcsFiltersTextResponseParams = TypedDict('JobsNcsFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsNcsFiltersStreamParams = TypedDict('JobsNcsFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsNcsFunctionalAreasDefaultParams = TypedDict('JobsNcsFunctionalAreasDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'area_id': NotRequired[int],
}, total=False)

JobsNcsFunctionalAreasTextResponseParams = TypedDict('JobsNcsFunctionalAreasTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'area_id': NotRequired[int],
}, total=False)

JobsNcsFunctionalAreasStreamParams = TypedDict('JobsNcsFunctionalAreasStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'area_id': NotRequired[int],
}, total=False)

JobsNcsInternationalDefaultParams = TypedDict('JobsNcsInternationalDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsNcsInternationalTextResponseParams = TypedDict('JobsNcsInternationalTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsNcsInternationalStreamParams = TypedDict('JobsNcsInternationalStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsNcsJobDefaultParams = TypedDict('JobsNcsJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsNcsJobTextResponseParams = TypedDict('JobsNcsJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsNcsJobStreamParams = TypedDict('JobsNcsJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsNcsSearchDefaultParams = TypedDict('JobsNcsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'states': NotRequired[list[str]],
    'cities': NotRequired[list[str]],
    'job_types': NotRequired[list[Literal['full_time', 'part_time', 'contract', 'internship', 'freelance']]],
    'functional_areas': NotRequired[list[str]],
    'functional_roles': NotRequired[list[str]],
    'skills': NotRequired[list[str]],
    'education': NotRequired[list[str]],
    'organizations': NotRequired[list[str]],
    'job_titles': NotRequired[list[str]],
    'categories': NotRequired[list[str]],
    'gender': NotRequired[Literal['male', 'female', 'any', 'transgender']],
    'min_experience': NotRequired[int],
    'max_experience': NotRequired[int],
    'min_salary': NotRequired[int],
    'max_salary': NotRequired[int],
    'posted_within_days': NotRequired[int],
    'government_only': NotRequired[bool],
    'ex_serviceman': NotRequired[bool],
    'pwd_welcome': NotRequired[bool],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'radius_km': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'newest', 'salary_high_to_low', 'salary_low_to_high']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsNcsSearchTextResponseParams = TypedDict('JobsNcsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'states': NotRequired[list[str]],
    'cities': NotRequired[list[str]],
    'job_types': NotRequired[list[Literal['full_time', 'part_time', 'contract', 'internship', 'freelance']]],
    'functional_areas': NotRequired[list[str]],
    'functional_roles': NotRequired[list[str]],
    'skills': NotRequired[list[str]],
    'education': NotRequired[list[str]],
    'organizations': NotRequired[list[str]],
    'job_titles': NotRequired[list[str]],
    'categories': NotRequired[list[str]],
    'gender': NotRequired[Literal['male', 'female', 'any', 'transgender']],
    'min_experience': NotRequired[int],
    'max_experience': NotRequired[int],
    'min_salary': NotRequired[int],
    'max_salary': NotRequired[int],
    'posted_within_days': NotRequired[int],
    'government_only': NotRequired[bool],
    'ex_serviceman': NotRequired[bool],
    'pwd_welcome': NotRequired[bool],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'radius_km': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'newest', 'salary_high_to_low', 'salary_low_to_high']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsNcsSearchStreamParams = TypedDict('JobsNcsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'states': NotRequired[list[str]],
    'cities': NotRequired[list[str]],
    'job_types': NotRequired[list[Literal['full_time', 'part_time', 'contract', 'internship', 'freelance']]],
    'functional_areas': NotRequired[list[str]],
    'functional_roles': NotRequired[list[str]],
    'skills': NotRequired[list[str]],
    'education': NotRequired[list[str]],
    'organizations': NotRequired[list[str]],
    'job_titles': NotRequired[list[str]],
    'categories': NotRequired[list[str]],
    'gender': NotRequired[Literal['male', 'female', 'any', 'transgender']],
    'min_experience': NotRequired[int],
    'max_experience': NotRequired[int],
    'min_salary': NotRequired[int],
    'max_salary': NotRequired[int],
    'posted_within_days': NotRequired[int],
    'government_only': NotRequired[bool],
    'ex_serviceman': NotRequired[bool],
    'pwd_welcome': NotRequired[bool],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'radius_km': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'newest', 'salary_high_to_low', 'salary_low_to_high']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsNcsSuggestDefaultParams = TypedDict('JobsNcsSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['job_titles', 'locations']],
    'q': Required[str],
}, total=False)

JobsNcsSuggestTextResponseParams = TypedDict('JobsNcsSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['job_titles', 'locations']],
    'q': Required[str],
}, total=False)

JobsNcsSuggestStreamParams = TypedDict('JobsNcsSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['job_titles', 'locations']],
    'q': Required[str],
}, total=False)

JobsNeaimsFiltersDefaultParams = TypedDict('JobsNeaimsFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsNeaimsFiltersTextResponseParams = TypedDict('JobsNeaimsFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsNeaimsFiltersStreamParams = TypedDict('JobsNeaimsFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsNeaimsJobDefaultParams = TypedDict('JobsNeaimsJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsNeaimsJobTextResponseParams = TypedDict('JobsNeaimsJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsNeaimsJobStreamParams = TypedDict('JobsNeaimsJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsNeaimsSearchDefaultParams = TypedDict('JobsNeaimsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'location': NotRequired[Literal['local', 'foreign']],
    'country': NotRequired[str],
    'city': NotRequired[str],
    'job_type': NotRequired[str],
    'experience_level': NotRequired[str],
    'work_style': NotRequired[str],
    'industry': NotRequired[str],
    'currency': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

JobsNeaimsSearchTextResponseParams = TypedDict('JobsNeaimsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'location': NotRequired[Literal['local', 'foreign']],
    'country': NotRequired[str],
    'city': NotRequired[str],
    'job_type': NotRequired[str],
    'experience_level': NotRequired[str],
    'work_style': NotRequired[str],
    'industry': NotRequired[str],
    'currency': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

JobsNeaimsSearchStreamParams = TypedDict('JobsNeaimsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'location': NotRequired[Literal['local', 'foreign']],
    'country': NotRequired[str],
    'city': NotRequired[str],
    'job_type': NotRequired[str],
    'experience_level': NotRequired[str],
    'work_style': NotRequired[str],
    'industry': NotRequired[str],
    'currency': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

JobsNeaimsSimilarDefaultParams = TypedDict('JobsNeaimsSimilarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsNeaimsSimilarTextResponseParams = TypedDict('JobsNeaimsSimilarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsNeaimsSimilarStreamParams = TypedDict('JobsNeaimsSimilarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsTaiwanjobsCodesDefaultParams = TypedDict('JobsTaiwanjobsCodesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['occupation', 'location', 'industry']],
}, total=False)

JobsTaiwanjobsCodesTextResponseParams = TypedDict('JobsTaiwanjobsCodesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['occupation', 'location', 'industry']],
}, total=False)

JobsTaiwanjobsCodesStreamParams = TypedDict('JobsTaiwanjobsCodesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['occupation', 'location', 'industry']],
}, total=False)

JobsTaiwanjobsFiltersDefaultParams = TypedDict('JobsTaiwanjobsFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsTaiwanjobsFiltersTextResponseParams = TypedDict('JobsTaiwanjobsFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsTaiwanjobsFiltersStreamParams = TypedDict('JobsTaiwanjobsFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsTaiwanjobsJobDefaultParams = TypedDict('JobsTaiwanjobsJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'employer_id': NotRequired[str],
    'hire_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JobsTaiwanjobsJobTextResponseParams = TypedDict('JobsTaiwanjobsJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'employer_id': NotRequired[str],
    'hire_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JobsTaiwanjobsJobStreamParams = TypedDict('JobsTaiwanjobsJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'employer_id': NotRequired[str],
    'hire_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

JobsTaiwanjobsSearchDefaultParams = TypedDict('JobsTaiwanjobsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'cities': NotRequired[list[str]],
    'districts': NotRequired[list[str]],
    'occupations': NotRequired[list[str]],
    'salary_type': NotRequired[Literal['monthly', 'daily', 'hourly', 'piecework']],
    'min_salary': NotRequired[int],
    'special_zone': NotRequired[Literal['teenager', 'aborigine', 'foreignspouse', 'newlife', 'woman']],
    'posted_within': NotRequired[Literal['today', '3_days', '1_week', '2_weeks', '1_month']],
    'industries': NotRequired[list[str]],
    'shifts': NotRequired[list[Literal['any', 'day', 'evening', 'night', 'two_shifts', 'three_shifts', 'four_shifts_two_rotations', 'part_time']]],
    'employment_term': NotRequired[Literal['short_term', 'non_short_term']],
    'rest_days': NotRequired[Literal['two_day_weekend', 'rotating', 'company_rules', 'scheduled']],
    'education': NotRequired[list[Literal['any', 'doctorate', 'master', 'bachelor', 'associate', 'high_school', 'junior_high', 'elementary']]],
    'experience': NotRequired[Literal['none', 'required']],
    'experience_years': NotRequired[int],
    'english': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'japanese': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'taiwanese': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'hakka': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'other_language': NotRequired[str],
    'other_language_level': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'listed_company': NotRequired[bool],
    'meals': NotRequired[Literal['provided', 'not_provided']],
    'lodging': NotRequired[Literal['provided', 'not_provided']],
    'disability': NotRequired[str],
    'friendly_items': NotRequired[list[str]],
    'online_apply': NotRequired[bool],
    'source': NotRequired[Literal['all', 'full_time', 'part_time', '104', '1111', '518', 'cakeresume', 'yes123']],
    'sort': NotRequired[Literal['updated_desc', 'updated_asc', 'location', 'education_desc', 'education_asc', 'salary_type_desc', 'salary_type_asc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsTaiwanjobsSearchTextResponseParams = TypedDict('JobsTaiwanjobsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'cities': NotRequired[list[str]],
    'districts': NotRequired[list[str]],
    'occupations': NotRequired[list[str]],
    'salary_type': NotRequired[Literal['monthly', 'daily', 'hourly', 'piecework']],
    'min_salary': NotRequired[int],
    'special_zone': NotRequired[Literal['teenager', 'aborigine', 'foreignspouse', 'newlife', 'woman']],
    'posted_within': NotRequired[Literal['today', '3_days', '1_week', '2_weeks', '1_month']],
    'industries': NotRequired[list[str]],
    'shifts': NotRequired[list[Literal['any', 'day', 'evening', 'night', 'two_shifts', 'three_shifts', 'four_shifts_two_rotations', 'part_time']]],
    'employment_term': NotRequired[Literal['short_term', 'non_short_term']],
    'rest_days': NotRequired[Literal['two_day_weekend', 'rotating', 'company_rules', 'scheduled']],
    'education': NotRequired[list[Literal['any', 'doctorate', 'master', 'bachelor', 'associate', 'high_school', 'junior_high', 'elementary']]],
    'experience': NotRequired[Literal['none', 'required']],
    'experience_years': NotRequired[int],
    'english': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'japanese': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'taiwanese': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'hakka': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'other_language': NotRequired[str],
    'other_language_level': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'listed_company': NotRequired[bool],
    'meals': NotRequired[Literal['provided', 'not_provided']],
    'lodging': NotRequired[Literal['provided', 'not_provided']],
    'disability': NotRequired[str],
    'friendly_items': NotRequired[list[str]],
    'online_apply': NotRequired[bool],
    'source': NotRequired[Literal['all', 'full_time', 'part_time', '104', '1111', '518', 'cakeresume', 'yes123']],
    'sort': NotRequired[Literal['updated_desc', 'updated_asc', 'location', 'education_desc', 'education_asc', 'salary_type_desc', 'salary_type_asc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsTaiwanjobsSearchStreamParams = TypedDict('JobsTaiwanjobsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'cities': NotRequired[list[str]],
    'districts': NotRequired[list[str]],
    'occupations': NotRequired[list[str]],
    'salary_type': NotRequired[Literal['monthly', 'daily', 'hourly', 'piecework']],
    'min_salary': NotRequired[int],
    'special_zone': NotRequired[Literal['teenager', 'aborigine', 'foreignspouse', 'newlife', 'woman']],
    'posted_within': NotRequired[Literal['today', '3_days', '1_week', '2_weeks', '1_month']],
    'industries': NotRequired[list[str]],
    'shifts': NotRequired[list[Literal['any', 'day', 'evening', 'night', 'two_shifts', 'three_shifts', 'four_shifts_two_rotations', 'part_time']]],
    'employment_term': NotRequired[Literal['short_term', 'non_short_term']],
    'rest_days': NotRequired[Literal['two_day_weekend', 'rotating', 'company_rules', 'scheduled']],
    'education': NotRequired[list[Literal['any', 'doctorate', 'master', 'bachelor', 'associate', 'high_school', 'junior_high', 'elementary']]],
    'experience': NotRequired[Literal['none', 'required']],
    'experience_years': NotRequired[int],
    'english': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'japanese': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'taiwanese': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'hakka': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'other_language': NotRequired[str],
    'other_language_level': NotRequired[Literal['none', 'basic', 'fair', 'fluent']],
    'listed_company': NotRequired[bool],
    'meals': NotRequired[Literal['provided', 'not_provided']],
    'lodging': NotRequired[Literal['provided', 'not_provided']],
    'disability': NotRequired[str],
    'friendly_items': NotRequired[list[str]],
    'online_apply': NotRequired[bool],
    'source': NotRequired[Literal['all', 'full_time', 'part_time', '104', '1111', '518', 'cakeresume', 'yes123']],
    'sort': NotRequired[Literal['updated_desc', 'updated_asc', 'location', 'education_desc', 'education_asc', 'salary_type_desc', 'salary_type_asc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsTeslaJobsJobDefaultParams = TypedDict('JobsTeslaJobsJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsTeslaJobsJobTextResponseParams = TypedDict('JobsTeslaJobsJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsTeslaJobsJobStreamParams = TypedDict('JobsTeslaJobsJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsTeslaJobsListDefaultParams = TypedDict('JobsTeslaJobsListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsTeslaJobsListTextResponseParams = TypedDict('JobsTeslaJobsListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsTeslaJobsListStreamParams = TypedDict('JobsTeslaJobsListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': NotRequired[str],
    'location': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsTyomarkkinatoriCodesDefaultParams = TypedDict('JobsTyomarkkinatoriCodesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'codeset': Required[Literal['municipality', 'region', 'country', 'language', 'work_time', 'work_time_detail', 'continuity_of_work', 'employment_relationship', 'source', 'industry', 'driving_license', 'wage_principle', 'wage_range', 'temporary_duration', 'criminal_record_check', 'permit_card', 'advertiser_type', 'posting_status']],
}, total=False)

JobsTyomarkkinatoriCodesTextResponseParams = TypedDict('JobsTyomarkkinatoriCodesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'codeset': Required[Literal['municipality', 'region', 'country', 'language', 'work_time', 'work_time_detail', 'continuity_of_work', 'employment_relationship', 'source', 'industry', 'driving_license', 'wage_principle', 'wage_range', 'temporary_duration', 'criminal_record_check', 'permit_card', 'advertiser_type', 'posting_status']],
}, total=False)

JobsTyomarkkinatoriCodesStreamParams = TypedDict('JobsTyomarkkinatoriCodesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'codeset': Required[Literal['municipality', 'region', 'country', 'language', 'work_time', 'work_time_detail', 'continuity_of_work', 'employment_relationship', 'source', 'industry', 'driving_license', 'wage_principle', 'wage_range', 'temporary_duration', 'criminal_record_check', 'permit_card', 'advertiser_type', 'posting_status']],
}, total=False)

JobsTyomarkkinatoriJobDefaultParams = TypedDict('JobsTyomarkkinatoriJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsTyomarkkinatoriJobTextResponseParams = TypedDict('JobsTyomarkkinatoriJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsTyomarkkinatoriJobStreamParams = TypedDict('JobsTyomarkkinatoriJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsTyomarkkinatoriOccupationsDefaultParams = TypedDict('JobsTyomarkkinatoriOccupationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsTyomarkkinatoriOccupationsTextResponseParams = TypedDict('JobsTyomarkkinatoriOccupationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsTyomarkkinatoriOccupationsStreamParams = TypedDict('JobsTyomarkkinatoriOccupationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsTyomarkkinatoriSearchDefaultParams = TypedDict('JobsTyomarkkinatoriSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'free_text_operator': NotRequired[Literal['AND', 'OR']],
    'region': NotRequired[list[Literal['01', '02', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '21']]],
    'municipality': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'foreign_countries': NotRequired[bool],
    'isco': NotRequired[list[str]],
    'work_time': NotRequired[list[Literal['01', '02']]],
    'work_time_detail': NotRequired[list[Literal['01', '02', '03', '04', '05', '06', '07', '08']]],
    'continuity_of_work': NotRequired[list[Literal['01', '02', '0201', '0202', '0203']]],
    'employment_relationship': NotRequired[list[Literal['01', '0101', '02', '03', '04']]],
    'posting_language': NotRequired[list[Literal['fi', 'sv', 'en']]],
    'work_language': NotRequired[list[str]],
    'source': NotRequired[list[Literal['TMT', 'ATMT', 'API', 'SYSTEM', 'KIPA']]],
    'official_municipality': NotRequired[list[str]],
    'published_after': NotRequired[str],
    'closes_before': NotRequired[str],
    'sort': NotRequired[Literal['LATEST', 'MOST_RELEVANT', 'CLOSING']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsTyomarkkinatoriSearchTextResponseParams = TypedDict('JobsTyomarkkinatoriSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'free_text_operator': NotRequired[Literal['AND', 'OR']],
    'region': NotRequired[list[Literal['01', '02', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '21']]],
    'municipality': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'foreign_countries': NotRequired[bool],
    'isco': NotRequired[list[str]],
    'work_time': NotRequired[list[Literal['01', '02']]],
    'work_time_detail': NotRequired[list[Literal['01', '02', '03', '04', '05', '06', '07', '08']]],
    'continuity_of_work': NotRequired[list[Literal['01', '02', '0201', '0202', '0203']]],
    'employment_relationship': NotRequired[list[Literal['01', '0101', '02', '03', '04']]],
    'posting_language': NotRequired[list[Literal['fi', 'sv', 'en']]],
    'work_language': NotRequired[list[str]],
    'source': NotRequired[list[Literal['TMT', 'ATMT', 'API', 'SYSTEM', 'KIPA']]],
    'official_municipality': NotRequired[list[str]],
    'published_after': NotRequired[str],
    'closes_before': NotRequired[str],
    'sort': NotRequired[Literal['LATEST', 'MOST_RELEVANT', 'CLOSING']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsTyomarkkinatoriSearchStreamParams = TypedDict('JobsTyomarkkinatoriSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'free_text_operator': NotRequired[Literal['AND', 'OR']],
    'region': NotRequired[list[Literal['01', '02', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '21']]],
    'municipality': NotRequired[list[str]],
    'country': NotRequired[list[str]],
    'foreign_countries': NotRequired[bool],
    'isco': NotRequired[list[str]],
    'work_time': NotRequired[list[Literal['01', '02']]],
    'work_time_detail': NotRequired[list[Literal['01', '02', '03', '04', '05', '06', '07', '08']]],
    'continuity_of_work': NotRequired[list[Literal['01', '02', '0201', '0202', '0203']]],
    'employment_relationship': NotRequired[list[Literal['01', '0101', '02', '03', '04']]],
    'posting_language': NotRequired[list[Literal['fi', 'sv', 'en']]],
    'work_language': NotRequired[list[str]],
    'source': NotRequired[list[Literal['TMT', 'ATMT', 'API', 'SYSTEM', 'KIPA']]],
    'official_municipality': NotRequired[list[str]],
    'published_after': NotRequired[str],
    'closes_before': NotRequired[str],
    'sort': NotRequired[Literal['LATEST', 'MOST_RELEVANT', 'CLOSING']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsUsajobsFiltersDefaultParams = TypedDict('JobsUsajobsFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsUsajobsFiltersTextResponseParams = TypedDict('JobsUsajobsFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsUsajobsFiltersStreamParams = TypedDict('JobsUsajobsFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsUsajobsJobDefaultParams = TypedDict('JobsUsajobsJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsUsajobsJobTextResponseParams = TypedDict('JobsUsajobsJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsUsajobsJobStreamParams = TypedDict('JobsUsajobsJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsUsajobsSearchDefaultParams = TypedDict('JobsUsajobsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'job_title': NotRequired[list[str]],
    'location': NotRequired[list[str]],
    'radius': NotRequired[Literal[5, 10, 25, 50, 100]],
    'hiring_path': NotRequired[list[Literal['public', 'fed-competitive', 'fed-excepted', 'fed-internal-search', 'fed-transition', 'land', 'vet', 'mspouse', 'nguard', 'student', 'graduates', 'ses', 'disability', 'overseas', 'native', 'peace', 'special-authorities']]],
    'department': NotRequired[list[str]],
    'agency': NotRequired[list[str]],
    'exclude_organizations': NotRequired[bool],
    'series': NotRequired[list[str]],
    'grade': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16']]],
    'salary_min': NotRequired[int],
    'salary_max': NotRequired[int],
    'appointment_type': NotRequired[list[Literal['15317', '15318', '15319', '15320', '15321', '15322', '15323', '15326', '15327', '15328', '15522']]],
    'work_schedule': NotRequired[list[Literal['1', '2', '3', '4', '5', '6']]],
    'travel': NotRequired[list[Literal['0', '1', '2', '5', '7', '8']]],
    'security_clearance': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '7', '8']]],
    'remote': NotRequired[bool],
    'telework': NotRequired[bool],
    'relocation': NotRequired[bool],
    'supervisory': NotRequired[bool],
    'sort': NotRequired[Literal['relevance', 'startdate', 'enddate', 'jobtitle', 'salary']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsUsajobsSearchTextResponseParams = TypedDict('JobsUsajobsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'job_title': NotRequired[list[str]],
    'location': NotRequired[list[str]],
    'radius': NotRequired[Literal[5, 10, 25, 50, 100]],
    'hiring_path': NotRequired[list[Literal['public', 'fed-competitive', 'fed-excepted', 'fed-internal-search', 'fed-transition', 'land', 'vet', 'mspouse', 'nguard', 'student', 'graduates', 'ses', 'disability', 'overseas', 'native', 'peace', 'special-authorities']]],
    'department': NotRequired[list[str]],
    'agency': NotRequired[list[str]],
    'exclude_organizations': NotRequired[bool],
    'series': NotRequired[list[str]],
    'grade': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16']]],
    'salary_min': NotRequired[int],
    'salary_max': NotRequired[int],
    'appointment_type': NotRequired[list[Literal['15317', '15318', '15319', '15320', '15321', '15322', '15323', '15326', '15327', '15328', '15522']]],
    'work_schedule': NotRequired[list[Literal['1', '2', '3', '4', '5', '6']]],
    'travel': NotRequired[list[Literal['0', '1', '2', '5', '7', '8']]],
    'security_clearance': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '7', '8']]],
    'remote': NotRequired[bool],
    'telework': NotRequired[bool],
    'relocation': NotRequired[bool],
    'supervisory': NotRequired[bool],
    'sort': NotRequired[Literal['relevance', 'startdate', 'enddate', 'jobtitle', 'salary']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsUsajobsSearchStreamParams = TypedDict('JobsUsajobsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'job_title': NotRequired[list[str]],
    'location': NotRequired[list[str]],
    'radius': NotRequired[Literal[5, 10, 25, 50, 100]],
    'hiring_path': NotRequired[list[Literal['public', 'fed-competitive', 'fed-excepted', 'fed-internal-search', 'fed-transition', 'land', 'vet', 'mspouse', 'nguard', 'student', 'graduates', 'ses', 'disability', 'overseas', 'native', 'peace', 'special-authorities']]],
    'department': NotRequired[list[str]],
    'agency': NotRequired[list[str]],
    'exclude_organizations': NotRequired[bool],
    'series': NotRequired[list[str]],
    'grade': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16']]],
    'salary_min': NotRequired[int],
    'salary_max': NotRequired[int],
    'appointment_type': NotRequired[list[Literal['15317', '15318', '15319', '15320', '15321', '15322', '15323', '15326', '15327', '15328', '15522']]],
    'work_schedule': NotRequired[list[Literal['1', '2', '3', '4', '5', '6']]],
    'travel': NotRequired[list[Literal['0', '1', '2', '5', '7', '8']]],
    'security_clearance': NotRequired[list[Literal['0', '1', '2', '3', '4', '5', '7', '8']]],
    'remote': NotRequired[bool],
    'telework': NotRequired[bool],
    'relocation': NotRequired[bool],
    'supervisory': NotRequired[bool],
    'sort': NotRequired[Literal['relevance', 'startdate', 'enddate', 'jobtitle', 'salary']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsUsajobsSuggestDefaultParams = TypedDict('JobsUsajobsSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['keyword', 'location', 'occupation', 'language']],
    'q': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

JobsUsajobsSuggestTextResponseParams = TypedDict('JobsUsajobsSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['keyword', 'location', 'occupation', 'language']],
    'q': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

JobsUsajobsSuggestStreamParams = TypedDict('JobsUsajobsSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['keyword', 'location', 'occupation', 'language']],
    'q': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

JobsWork24CodesDefaultParams = TypedDict('JobsWork24CodesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['region', 'occupation', 'license', 'subway']],
    'parent': NotRequired[str],
}, total=False)

JobsWork24CodesTextResponseParams = TypedDict('JobsWork24CodesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['region', 'occupation', 'license', 'subway']],
    'parent': NotRequired[str],
}, total=False)

JobsWork24CodesStreamParams = TypedDict('JobsWork24CodesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['region', 'occupation', 'license', 'subway']],
    'parent': NotRequired[str],
}, total=False)

JobsWork24FiltersDefaultParams = TypedDict('JobsWork24FiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsWork24FiltersTextResponseParams = TypedDict('JobsWork24FiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsWork24FiltersStreamParams = TypedDict('JobsWork24FiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsWork24JobDefaultParams = TypedDict('JobsWork24JobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'info_type': NotRequired[str],
    'info_group': NotRequired[str],
}, total=False)

JobsWork24JobTextResponseParams = TypedDict('JobsWork24JobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'info_type': NotRequired[str],
    'info_group': NotRequired[str],
}, total=False)

JobsWork24JobStreamParams = TypedDict('JobsWork24JobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'info_type': NotRequired[str],
    'info_group': NotRequired[str],
}, total=False)

JobsWork24SearchDefaultParams = TypedDict('JobsWork24SearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': NotRequired[str],
    'exclude_keyword': NotRequired[str],
    'keyword_scope': NotRequired[str],
    'occupation_codes': NotRequired[str],
    'region_codes': NotRequired[str],
    'station_codes': NotRequired[str],
    'pay_type': NotRequired[Literal['Y', 'M', 'D', 'H']],
    'min_pay': NotRequired[int],
    'max_pay': NotRequired[int],
    'career_types': NotRequired[str],
    'career_min_years': NotRequired[int],
    'career_max_years': NotRequired[int],
    'education': NotRequired[str],
    'sources': NotRequired[str],
    'employment_types': NotRequired[str],
    'contract_months': NotRequired[str],
    'company_types': NotRequired[str],
    'hire_types': NotRequired[str],
    'work_days': NotRequired[str],
    'deadline_within': NotRequired[Literal['D-0', 'D-1', 'D-3', 'W-1', 'W-2', 'M-1']],
    'deadline_from': NotRequired[str],
    'deadline_to': NotRequired[str],
    'posted_within': NotRequired[Literal['D-0', 'D-3', 'W-1', 'W-2', 'M-1']],
    'posted_from': NotRequired[str],
    'posted_to': NotRequired[str],
    'conditions': NotRequired[str],
    'meals': NotRequired[str],
    'benefits': NotRequired[str],
    'benefits_match': NotRequired[Literal['O', 'A']],
    'disability_hiring': NotRequired[str],
    'military_service': NotRequired[str],
    'license_codes': NotRequired[str],
    'required_licenses_only': NotRequired[bool],
    'languages': NotRequired[str],
    'computer_skills': NotRequired[str],
    'preferences': NotRequired[str],
    'sort': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[10, 30, 50]],
}, total=False)

JobsWork24SearchTextResponseParams = TypedDict('JobsWork24SearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': NotRequired[str],
    'exclude_keyword': NotRequired[str],
    'keyword_scope': NotRequired[str],
    'occupation_codes': NotRequired[str],
    'region_codes': NotRequired[str],
    'station_codes': NotRequired[str],
    'pay_type': NotRequired[Literal['Y', 'M', 'D', 'H']],
    'min_pay': NotRequired[int],
    'max_pay': NotRequired[int],
    'career_types': NotRequired[str],
    'career_min_years': NotRequired[int],
    'career_max_years': NotRequired[int],
    'education': NotRequired[str],
    'sources': NotRequired[str],
    'employment_types': NotRequired[str],
    'contract_months': NotRequired[str],
    'company_types': NotRequired[str],
    'hire_types': NotRequired[str],
    'work_days': NotRequired[str],
    'deadline_within': NotRequired[Literal['D-0', 'D-1', 'D-3', 'W-1', 'W-2', 'M-1']],
    'deadline_from': NotRequired[str],
    'deadline_to': NotRequired[str],
    'posted_within': NotRequired[Literal['D-0', 'D-3', 'W-1', 'W-2', 'M-1']],
    'posted_from': NotRequired[str],
    'posted_to': NotRequired[str],
    'conditions': NotRequired[str],
    'meals': NotRequired[str],
    'benefits': NotRequired[str],
    'benefits_match': NotRequired[Literal['O', 'A']],
    'disability_hiring': NotRequired[str],
    'military_service': NotRequired[str],
    'license_codes': NotRequired[str],
    'required_licenses_only': NotRequired[bool],
    'languages': NotRequired[str],
    'computer_skills': NotRequired[str],
    'preferences': NotRequired[str],
    'sort': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[10, 30, 50]],
}, total=False)

JobsWork24SearchStreamParams = TypedDict('JobsWork24SearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': NotRequired[str],
    'exclude_keyword': NotRequired[str],
    'keyword_scope': NotRequired[str],
    'occupation_codes': NotRequired[str],
    'region_codes': NotRequired[str],
    'station_codes': NotRequired[str],
    'pay_type': NotRequired[Literal['Y', 'M', 'D', 'H']],
    'min_pay': NotRequired[int],
    'max_pay': NotRequired[int],
    'career_types': NotRequired[str],
    'career_min_years': NotRequired[int],
    'career_max_years': NotRequired[int],
    'education': NotRequired[str],
    'sources': NotRequired[str],
    'employment_types': NotRequired[str],
    'contract_months': NotRequired[str],
    'company_types': NotRequired[str],
    'hire_types': NotRequired[str],
    'work_days': NotRequired[str],
    'deadline_within': NotRequired[Literal['D-0', 'D-1', 'D-3', 'W-1', 'W-2', 'M-1']],
    'deadline_from': NotRequired[str],
    'deadline_to': NotRequired[str],
    'posted_within': NotRequired[Literal['D-0', 'D-3', 'W-1', 'W-2', 'M-1']],
    'posted_from': NotRequired[str],
    'posted_to': NotRequired[str],
    'conditions': NotRequired[str],
    'meals': NotRequired[str],
    'benefits': NotRequired[str],
    'benefits_match': NotRequired[Literal['O', 'A']],
    'disability_hiring': NotRequired[str],
    'military_service': NotRequired[str],
    'license_codes': NotRequired[str],
    'required_licenses_only': NotRequired[bool],
    'languages': NotRequired[str],
    'computer_skills': NotRequired[str],
    'preferences': NotRequired[str],
    'sort': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[10, 30, 50]],
}, total=False)

JobsWorkforceaustraliaFiltersDefaultParams = TypedDict('JobsWorkforceaustraliaFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

JobsWorkforceaustraliaFiltersTextResponseParams = TypedDict('JobsWorkforceaustraliaFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

JobsWorkforceaustraliaFiltersStreamParams = TypedDict('JobsWorkforceaustraliaFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

JobsWorkforceaustraliaInDemandDefaultParams = TypedDict('JobsWorkforceaustraliaInDemandDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'size': NotRequired[int],
}, total=False)

JobsWorkforceaustraliaInDemandTextResponseParams = TypedDict('JobsWorkforceaustraliaInDemandTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'size': NotRequired[int],
}, total=False)

JobsWorkforceaustraliaInDemandStreamParams = TypedDict('JobsWorkforceaustraliaInDemandStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'size': NotRequired[int],
}, total=False)

JobsWorkforceaustraliaJobDefaultParams = TypedDict('JobsWorkforceaustraliaJobDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

JobsWorkforceaustraliaJobTextResponseParams = TypedDict('JobsWorkforceaustraliaJobTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

JobsWorkforceaustraliaJobStreamParams = TypedDict('JobsWorkforceaustraliaJobStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

JobsWorkforceaustraliaOccupationsDefaultParams = TypedDict('JobsWorkforceaustraliaOccupationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'industry_code': Required[Literal['111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '122', '123', '124', '125', '126', '127', '128', '129', '130', '131', '132', '133', '134', '135', '136', '137', '138']],
}, total=False)

JobsWorkforceaustraliaOccupationsTextResponseParams = TypedDict('JobsWorkforceaustraliaOccupationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'industry_code': Required[Literal['111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '122', '123', '124', '125', '126', '127', '128', '129', '130', '131', '132', '133', '134', '135', '136', '137', '138']],
}, total=False)

JobsWorkforceaustraliaOccupationsStreamParams = TypedDict('JobsWorkforceaustraliaOccupationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'industry_code': Required[Literal['111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '122', '123', '124', '125', '126', '127', '128', '129', '130', '131', '132', '133', '134', '135', '136', '137', '138']],
}, total=False)

JobsWorkforceaustraliaSearchDefaultParams = TypedDict('JobsWorkforceaustraliaSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'location_codes': NotRequired[str],
    'industry_code': NotRequired[Literal['111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '122', '123', '124', '125', '126', '127', '128', '129', '130', '131', '132', '133', '134', '135', '136', '137', '138']],
    'occupation_codes': NotRequired[str],
    'tenure': NotRequired[Literal['N', 'P', 'T']],
    'work_type': NotRequired[Literal['C', 'F', 'P']],
    'salary': NotRequired[Literal['SLAA', 'SLAW', 'SLCM', 'SLHR', 'SLL1', 'SLL2', 'SLL3', 'SLL4', 'SLL5', 'SLNS']],
    'site_code': NotRequired[str],
    'job_age': NotRequired[int],
    'special_vacancy_type': NotRequired[Literal['AEC', 'DFE', 'DIN', 'FIO', 'ILR', 'NDIS', 'REM', 'RJP', 'AP', 'BO', 'CO', 'GO', 'HA', 'IN', 'WF']],
    'exclude_external': NotRequired[bool],
    'exclude_commission': NotRequired[bool],
    'apprentice': NotRequired[bool],
    'business_opportunity': NotRequired[bool],
    'commission': NotRequired[bool],
    'defence': NotRequired[bool],
    'government': NotRequired[bool],
    'harvest': NotRequired[bool],
    'indigenous': NotRequired[bool],
    'work_experience': NotRequired[bool],
    'vacancy_ids': NotRequired[str],
    'exclude_vacancy_ids': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'title_asc', 'title_desc', 'date_asc', 'date_desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsWorkforceaustraliaSearchTextResponseParams = TypedDict('JobsWorkforceaustraliaSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'location_codes': NotRequired[str],
    'industry_code': NotRequired[Literal['111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '122', '123', '124', '125', '126', '127', '128', '129', '130', '131', '132', '133', '134', '135', '136', '137', '138']],
    'occupation_codes': NotRequired[str],
    'tenure': NotRequired[Literal['N', 'P', 'T']],
    'work_type': NotRequired[Literal['C', 'F', 'P']],
    'salary': NotRequired[Literal['SLAA', 'SLAW', 'SLCM', 'SLHR', 'SLL1', 'SLL2', 'SLL3', 'SLL4', 'SLL5', 'SLNS']],
    'site_code': NotRequired[str],
    'job_age': NotRequired[int],
    'special_vacancy_type': NotRequired[Literal['AEC', 'DFE', 'DIN', 'FIO', 'ILR', 'NDIS', 'REM', 'RJP', 'AP', 'BO', 'CO', 'GO', 'HA', 'IN', 'WF']],
    'exclude_external': NotRequired[bool],
    'exclude_commission': NotRequired[bool],
    'apprentice': NotRequired[bool],
    'business_opportunity': NotRequired[bool],
    'commission': NotRequired[bool],
    'defence': NotRequired[bool],
    'government': NotRequired[bool],
    'harvest': NotRequired[bool],
    'indigenous': NotRequired[bool],
    'work_experience': NotRequired[bool],
    'vacancy_ids': NotRequired[str],
    'exclude_vacancy_ids': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'title_asc', 'title_desc', 'date_asc', 'date_desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsWorkforceaustraliaSearchStreamParams = TypedDict('JobsWorkforceaustraliaSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'location_codes': NotRequired[str],
    'industry_code': NotRequired[Literal['111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '122', '123', '124', '125', '126', '127', '128', '129', '130', '131', '132', '133', '134', '135', '136', '137', '138']],
    'occupation_codes': NotRequired[str],
    'tenure': NotRequired[Literal['N', 'P', 'T']],
    'work_type': NotRequired[Literal['C', 'F', 'P']],
    'salary': NotRequired[Literal['SLAA', 'SLAW', 'SLCM', 'SLHR', 'SLL1', 'SLL2', 'SLL3', 'SLL4', 'SLL5', 'SLNS']],
    'site_code': NotRequired[str],
    'job_age': NotRequired[int],
    'special_vacancy_type': NotRequired[Literal['AEC', 'DFE', 'DIN', 'FIO', 'ILR', 'NDIS', 'REM', 'RJP', 'AP', 'BO', 'CO', 'GO', 'HA', 'IN', 'WF']],
    'exclude_external': NotRequired[bool],
    'exclude_commission': NotRequired[bool],
    'apprentice': NotRequired[bool],
    'business_opportunity': NotRequired[bool],
    'commission': NotRequired[bool],
    'defence': NotRequired[bool],
    'government': NotRequired[bool],
    'harvest': NotRequired[bool],
    'indigenous': NotRequired[bool],
    'work_experience': NotRequired[bool],
    'vacancy_ids': NotRequired[str],
    'exclude_vacancy_ids': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'title_asc', 'title_desc', 'date_asc', 'date_desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

JobsWorkforceaustraliaSuggestDefaultParams = TypedDict('JobsWorkforceaustraliaSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

JobsWorkforceaustraliaSuggestTextResponseParams = TypedDict('JobsWorkforceaustraliaSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

JobsWorkforceaustraliaSuggestStreamParams = TypedDict('JobsWorkforceaustraliaSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)
