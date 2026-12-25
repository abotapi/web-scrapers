# PChome 24h Scraper

Scrape PChome 24h (24h.pchome.com.tw) products across Taiwan by keyword, category, store, brand or URL. Extract product names, prices, discounts, stock availability, variants, ratings, categories and images. Ideal for price monitoring, competitor analysis and market research.

**[Open PChome 24h Scraper on Apify](https://apify.com/abotapi/pchome-24h-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~pchome-24h-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["iphone"], "sortBy": "sale/dc", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | What do you want to scrape |
| `searchTerms` | array | Search keywords |
| `sortBy` | string | Sort by |
| `minPrice` | integer | Minimum price (TWD) |
| `maxPrice` | integer | Maximum price (TWD) |
| `keywords` | array | Keywords (alias) |
| `bulkInput` | string | Bulk keywords (alias) |
| `sort` | string | Sort (alias) |
| `priceMin` | integer | Minimum price (alias) |
| `priceMax` | integer | Maximum price (alias) |
| `urls` | array | PChome 24h links |
| `fetchDetails` | boolean | Add product details |
| `maxReviews` | integer | Max reviews per product |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy |
| `proxyConfiguration` | object | Proxy configuration (alias) |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
| `baselineDatasetId` | string | Start from an existing dataset (increm |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact update rows (incremental mode  |
| `expireAfterMissedScans` | integer | Expire after N missed full scans (incr |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/pchome-24h-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `product_id` | string |
| `product_url` | string |
| `title` | string |
| `nick` | string |
| `sales_name` | string |
| `description` | string |
| `tagline` | string |
| `brand` | string |
| `brand_names` | list |
| `brand_id` | string |
| `price` | integer |
| `original_price` | integer |
| `lowest_price` | integer |
| `regular_price` | integer |
| `prime_price` | null |
| `discount_pct` | integer |
| `discount_text` | null |
| `currency` | string |
| `rating` | integer |
| `review_count` | integer |
| `reviews` | list |
| `reviews_delivered` | integer |
| `stock_qty` | integer |
| `stock_status` | string |
| `sale_status` | string |
| `sale_status_code` | integer |
| `is_24h_arrival` | boolean |
| `is_pchome_official` | boolean |
| `is_on_sale` | boolean |
| `is_preorder` | boolean |
| `preorder_date` | null |
| `has_coupon` | boolean |
| `coupon_act_ids` | null |
| `category_ids` | list |
| `category_path` | list |
| `store_id` | string |
| `seller` | string |
| `author` | null |
| `publish_date` | null |

---

[← All scrapers](../../README.md)
