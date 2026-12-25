"""Myer Scraper: minimal example. Docs: https://apify.com/abotapi/myer-au-scraper

pip install "apify-client>=3"
APIFY_TOKEN=<your token> python example.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("abotapi/myer-au-scraper").call(
    run_input={
        "productMode": "search",
        "queries": ["perfume"],
        "urls": ["https://www.myer.com.au/c/beauty/skincare", "https://www.myer.com.au/c/beauty/skincare/eye-creams", "https://www.myer.com.au/c/beauty/skincare?pageNumber=2", "https://www.myer.com.au/c/beauty/skincare?pageNumber=1&sort=price-desc&brand=Clarins", "https://www.myer.com.au/search?query=nike%20shoes", "https://www.myer.com.au/search?query=nike%20shoes&pageNumber=2", "https://www.myer.com.au/search?query=perfume", "https://www.myer.com.au/p/chanel-nourish-soften-illuminate", "https://www.myer.com.au/b/chanel", "https://www.myer.com.au/c/beauty/featured-beauty-brands/featured-brand-chanel", "https://www.myer.com.au/shop/mystore/beauty", "https://m.myer.com.au/c/beauty/skincare", "https://myer.com.au/c/beauty/skincare", "https://www.myer.com.au/c/offers/wardrobe-wins/wardrobe-wins-men/wardrobe-wins-men-clothing?facets=mv--sale_type--402520off", "https://www.myer.com.au/promo/SH27-WK12-KIDS-BUY-2-SAVE-40-411917"],
        "sortBy": "relevance",
        "maxReviewsPerProduct": 10,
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
