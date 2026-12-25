# TikTok Shop Scraper

Scrape TikTok Shop by keyword, category or product URL. Extract prices, discounts, sales, ratings, images, shops, variants and reviews. Optional details include descriptions and rating breakdowns. Supports incremental monitoring.

**[Open TikTok Shop Scraper on Apify](https://apify.com/abotapi/tiktok-shop-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~tiktok-shop-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "category", "queries": ["phone case"], "maxItems": 10, "maxPages": 1, "maxReviewsPerProduct": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "US"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `categoryUrls` | array | Category links |
| `includeSubcategories` | boolean | Include subcategories |
| `queries` | array | Search keywords |
| `productUrls` | array | Product links |
| `maxItems` | integer | Max listings |
| `maxPages` | integer | Max pages (optional) |
| `fetchDetails` | boolean | Fetch product details |
| `includeReviews` | boolean | Include item reviews |
| `maxReviewsPerProduct` | integer | Max reviews per product |
| `proxy` | object | Proxy configuration |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/tiktok-shop-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `productId` | string |
| `title` | string |
| `url` | string |
| `categoryPath` | list |
| `price` | float |
| `currency` | string |
| `originalPrice` | null |
| `discountPercent` | null |
| `soldCount` | integer |
| `rating` | null |
| `reviewCount` | integer |
| `ratingHistogram` | null |
| `images` | list |
| `shopName` | string |
| `description` | string |
| `variations` | list |
| `reviews` | list |
| `searchMode` | string |
| `shopId` | string |
| `product_id` | string |
| `product_title` | string |
| `review_count` | integer |
| `cover_url` | string |
| `total_sale_cnt` | integer |
| `min_price` | float |
| `max_price` | float |
| `avg_price` | float |
| `seller` | object |
| `resultSource` | string |
| `sellerRating` | float |
| `sellerProductCount` | integer |
| `skus` | list |
| `categories` | list |
| `id` | string |
| `sold` | integer |
| `available` | boolean |
| `final_price` | float |
| `initial_price_low` | float |
| `initial_price_high` | float |
| `final_price_low` | float |

---

[← All scrapers](../../README.md)
