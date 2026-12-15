import os

from crawlora_jobs import JobsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with JobsClient(api_key=api_key) as client:
    company_search = client.company_search(slug='openai')
    print('company_search', company_search)
    ashby_board = client.ashby_board(org='openai', include_compensation=True)
    print('ashby_board', ashby_board)
