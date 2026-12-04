"""Sam's Club Scraper: minimal example. Docs: https://apify.com/abotapi/samsclub-scraper

pip install "apify-client>=3"
APIFY_TOKEN=<your token> python example.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("abotapi/samsclub-scraper").call(
    run_input={
        "market": "us",
        "mode": "search",
        "queries": ["coffee"],
        "slugKeywords": ["paper towels"],
        "categoryKeywords": ["paper towels"],
        "sortBy": "relevance",
        "maxReviewsPerProduct": 10,
        "reviewSort": "relevance",
        "maxItems": 10,
        "maxPages": 1,
        "proxy": {"useApifyProxy": True},
        "changeScope": "all",
    },
    logger=None,  # don't stream the run log to your console
)

items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} items")
for item in items[:3]:
    print(json.dumps(item, ensure_ascii=False)[:300])
