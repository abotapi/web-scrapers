"""Ounass Scraper: minimal example. Docs: https://apify.com/abotapi/ounass-scraper

pip install "apify-client>=3"
APIFY_TOKEN=<your token> python example.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("abotapi/ounass-scraper").call(
    run_input={
        "mode": "search",
        "searchTerms": ["prada bag"],
        "department": "women",
        "categories": ["women/bags"],
        "market": "AE",
        "language": "en",
        "sortBy": "popularity",
        "maxItems": 10,
        "proxy": {"useApifyProxy": True, "apifyProxyGroups": ["RESIDENTIAL"]},
        "changeScope": "all",
    },
    logger=None,  # don't stream the run log to your console
)

items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} items")
for item in items[:3]:
    print(json.dumps(item, ensure_ascii=False)[:300])
