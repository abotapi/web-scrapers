"""Australia Financial Adviser OSINT Scraper: minimal example. Docs: https://apify.com/abotapi/financial-adviser-osint-au

pip install "apify-client>=3"
APIFY_TOKEN=<your token> python example.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("abotapi/financial-adviser-osint-au").call(
    run_input={
        "mode": "search",
        "names": ["Todd Stanford"],
        "adviserNumbers": ["222780", "https://www.adviserratings.com.au/adviser/222883/Michael-Williams", "https://moneysmart.gov.au/financial-advice/financial-advisers-register#!id=0229481"],
        "maxReviewsPerAdviser": 10,
        "maxItems": 10,
    },
    logger=None,  # don't stream the run log to your console
)

items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} items")
for item in items[:3]:
    print(json.dumps(item, ensure_ascii=False)[:300])
