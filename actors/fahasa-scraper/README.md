# Fahasa Scraper

Scrape Fahasa (fahasa.com) books and stationery by keyword, category or URL. Extract product names, prices, original prices, discounts, stock availability, ratings, monthly orders, series, authors, publishers, categories and full image galleries.

**[Open Fahasa Scraper on Apify](https://apify.com/abotapi-labs/fahasa-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~fahasa-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["nha gia kim"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search terms |
| `inStockOnly` | boolean | In stock only |
| `minPrice` | number | Minimum price (VND) |
| `maxPrice` | number | Maximum price (VND) |
| `sortBy` | string | Sort results by |
| `urls` | array | Fahasa links |
| `fetchDetails` | boolean | Fetch full product details |
| `maxPages` | integer | Max pages per source |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Exclude already delivered rows |
| `changeScope` | string | Change scope (incremental mode only) |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Expire after missed scans (incremental |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `chatBotToken` | string | Chat bot token |
| `chatBotChatId` | string | Chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi-labs/fahasa-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `sku` | string |
| `title` | string |
| `url` | string |
| `thumbnail` | string |
| `images` | list |
| `price` | integer |
| `original_price` | integer |
| `discount` | integer |
| `currency` | string |
| `stock_status` | string |
| `availability` | string |
| `soon_release` | boolean |
| `num_orders_month` | integer |
| `rating_summary` | integer |
| `rating_count` | integer |
| `series_id` | string |
| `episode` | null |
| `type_id` | string |
| `description` | string |
| `author` | string |
| `translator` | string |
| `publisher` | string |
| `publication_year` | integer |
| `supplier` | string |
| `brand` | null |
| `origin` | null |
| `age` | null |
| `weight_g` | integer |
| `dimensions` | string |
| `page_count` | integer |
| `cover_format` | string |
| `cat_1` | string |
| `cat_2` | string |
| `cat_3` | string |
| `cat_4` | null |
| `categories` | list |
| `category_url` | string |
| `price_valid_until` | string |
| `other_attributes` | null |

---

[← All scrapers](../../README.md)
