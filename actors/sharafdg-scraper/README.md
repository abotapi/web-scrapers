# Sharaf DG Scraper

Scrape Sharaf DG (sharafdg.com) products across the UAE, Saudi Arabia, Bahrain, Oman and Egypt in English and Arabic: prices, discounts, stock, specifications, images, ratings, seller offers and per-store availability. Search by keyword, category or brand, or paste links.

**[Open Sharaf DG Scraper on Apify](https://apify.com/abotapi/sharafdg-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~sharafdg-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["iphone"], "market": "uae", "sellerType": "all", "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `market` | string | Market |
| `categories` | array | Categories |
| `brands` | array | Brands |
| `tags` | array | Product tags |
| `sellerType` | string | Seller |
| `sortBy` | string | Sort by |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `minRating` | number | Minimum rating |
| `minDiscount` | integer | Minimum discount (%) |
| `inStockOnly` | boolean | In stock only |
| `onSaleOnly` | boolean | On sale only |
| `urls` | array | Links to read |
| `startUrls` | array | Start URLs (alias of Links to read) |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `proxy` | object | Proxy configuration |
| `proxyConfiguration` | object | Proxy configuration (alias) |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/sharafdg-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `id` | string |
| `sku` | string |
| `main_sku` | string |
| `old_sku` | null |
| `model_number` | string |
| `title` | string |
| `title_ar` | string |
| `url` | string |
| `url_ar` | string |
| `description_html` | string |
| `description_ar` | string |
| `excerpt` | string |
| `excerpt_ar` | string |
| `brand` | string |
| `brand_ar` | string |
| `categories` | list |
| `categories_ar` | list |
| `parent_category` | string |
| `parent_category_ar` | string |
| `product_type` | string |
| `product_type_ar` | string |
| `tags` | list |
| `tags_ar` | list |
| `market` | string |
| `country` | string |
| `currency` | string |
| `price` | float |
| `regular_price` | float |
| `sale_price` | float |
| `discount_percent` | integer |
| `discount_amount` | integer |
| `savings` | string |
| `store_price` | integer |
| `store_was_price` | integer |
| `in_stock` | boolean |
| `free_shipping` | boolean |
| `images` | list |
| `image` | string |
| `rating` | float |

---

[← All scrapers](../../README.md)
