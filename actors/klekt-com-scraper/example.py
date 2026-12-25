"""SSF Shop Scraper: minimal example. Docs: https://apify.com/abotapi/klekt-com-scraper

pip install "apify-client>=3"
APIFY_TOKEN=<your token> python example.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("abotapi/klekt-com-scraper").call(
    run_input={
        "mode": "urls",
        "searchTerms": ["니트"],
        "sortBy": "relevance",
        "urls": ["https://www.ssfshop.com/New-In/list?dspCtgryNo=SFMA41A14", "https://www.ssfshop.com/New-In/list?dspCtgryNo=SFMA41A14&currentPage=2", "https://www.ssfshop.com/New-In/list?dspCtgryNo=SFMA41A14&sortColumn=LWET_PRC_SEQ", "https://www.ssfshop.com/8seconds/main?dspCtgryNo=&brandShopNo=BDMA07A01&brndShopId=8SBSS", "https://www.ssfshop.com/search/result?keyword=%EB%82%A8%EB%B0%94%EC%A7%80", "https://www.ssfshop.com/8-seconds/GM0025062354402/good"],
        "maxReviews": 10,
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
