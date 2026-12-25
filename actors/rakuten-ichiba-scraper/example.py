"""Rakuten Japan & Taiwan Scraper: minimal example. Docs: https://apify.com/abotapi/rakuten-ichiba-scraper

pip install "apify-client>=3"
APIFY_TOKEN=<your token> python example.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("abotapi/rakuten-ichiba-scraper").call(
    run_input={
        "country": "jp",
        "mode": "search",
        "urlSource": "editor",
        "queries": ["コーヒー"],
        "sortBy": "standard",
        "condition": "any",
        "maxItems": 10,
        "maxPages": 1,
        "maxReviewsPerItem": 10,
        "proxy": {"useApifyProxy": True},
    },
    logger=None,  # don't stream the run log to your console
)

items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} items")
for item in items[:3]:
    print(json.dumps(item, ensure_ascii=False)[:300])
