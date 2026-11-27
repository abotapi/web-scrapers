"""TIDAL Scraper: minimal example. Docs: https://apify.com/abotapi/tidal-catalog-scraper

pip install "apify-client>=3"
APIFY_TOKEN=<your token> python example.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("abotapi/tidal-catalog-scraper").call(
    run_input={
        "mode": "url",
        "queries": ["Daft Punk"],
        "urls": ["https://tidal.com/album/1550545", "https://tidal.com/artist/8847", "https://tidal.com/track/1550546", "https://tidal.com/playlist/36ea71a8-445e-41a4-82ab-6628c581535d", "https://tidal.com/browse/artist/3566", "https://listen.tidal.com/album/77646169"],
        "searchType": "tracks",
        "countryCode": "US",
        "maxItems": 10,
        "maxPages": 1,
        "proxy": {"useApifyProxy": True},
    },
    logger=None,  # don't stream the run log to your console
)

items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} items")
for item in items[:3]:
    print(json.dumps(item, ensure_ascii=False)[:300])
