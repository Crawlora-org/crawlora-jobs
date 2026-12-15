"""Typed Jobs client for the Crawlora hosted API."""

from .platform import JobsClient, AsyncJobsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = JobsClient
AsyncClient = AsyncJobsClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Jobs'
PLATFORM = 'jobs'
CONTRACT_REVISION = 'sha256:4373d932dea2a33efde77bfc0ccf1f75ea883e62134298c16ba0f5f493a69921'

__all__ = [
    "JobsClient", "AsyncJobsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
