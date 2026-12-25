"""GetYourGuide Scraper: minimal example. Docs: https://apify.com/abotapi/getyourguide-scraper

pip install "apify-client>=3"
APIFY_TOKEN=<your token> python example.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("abotapi/getyourguide-scraper").call(
    run_input={
        "mode": "search",
        "queries": ["paris"],
        "sortBy": "popularity",
        "minRating": "0",
        "maxPages": 1,
        "maxItems": 10,
        "maxReviewsPerActivity": 10,
        "minReviewRating": "0",
        "currency": "USD",
        "language": "en-US",
        "proxy": {"useApifyProxy": True},
        "changeScope": "all",
        "maxResults": 10,
        "limit": 10,
        "maxReviewsPerItem": 10,
    },
    logger=None,  # don't stream the run log to your console
)

items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} items")
for item in items[:3]:
    print(json.dumps(item, ensure_ascii=False)[:300])
