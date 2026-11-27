"""Google Maps Scraper: minimal example. Docs: https://apify.com/abotapi/google-maps-scraper

pip install "apify-client>=3"
APIFY_TOKEN=<your token> python example.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("abotapi/google-maps-scraper").call(
    run_input={
        "searchStringsArray": ["restaurants"],
        "startUrls": [{"url": "https://www.google.com/maps/place/Louvre+Museum/data=!4m7!3m6!1s0x47e671d877937b0f:0xb975fcfa192f84d4!8m2!3d48.8606111!4d2.337644!16zL20vMDRnZHI!19sChIJD3uTd9hx5kcR1IQvGfr8dbk?hl=en"}],
        "location": "New York, NY",
        "maxReviews": 10,
        "reviewsSort": "relevant",
        "language": "en",
        "proxyConfiguration": {"useApifyProxy": False},
    },
    logger=None,  # don't stream the run log to your console
)

items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} items")
for item in items[:3]:
    print(json.dumps(item, ensure_ascii=False)[:300])
