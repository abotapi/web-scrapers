# Kakaku.com Scraper

Scrape Kakaku.com Japan by keyword, category or URL. Extract lowest and highest prices, shop offers, shipping costs, stock availability, specifications, ratings, reviews, rankings, price history and product variants. Ideal for price comparison and market research.

**[Open Kakaku.com Scraper on Apify](https://apify.com/abotapi/kakaku-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~kakaku-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["iphone"], "sortBy": "popular", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all", "maxResults": 10}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | What do you want to scrape |
| `searchTerms` | array | Search keywords |
| `category` | string | Category |
| `sortBy` | string | Sort by |
| `minPrice` | integer | Minimum price (yen) |
| `maxPrice` | integer | Maximum price (yen) |
| `minRating` | number | Minimum rating |
| `includeAds` | boolean | Include sponsored rows |
| `urls` | array | Links |
| `fetchDetails` | boolean | Add product details |
| `includePriceHistory` | boolean | Add price history |
| `maxReviews` | integer | Max reviews per product |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy |
| `excludeAlreadyDelivered` | boolean | Skip listings delivered by earlier run |
| `changeScope` | string | Change scope (incremental mode only) |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Expire after missed scans (incremental |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |
| `categories` | array | Categories |
| `scrapeMode` | string | Scrape mode |
| `sort` | string | Sort (alias) |
| `maxResults` | integer | Max results (alias) |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/kakaku-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `item_id` | string |
| `model_id` | string |
| `url` | string |
| `name` | string |
| `description` | string |
| `maker` | string |
| `category` | string |
| `category_path` | list |
| `breadcrumbs` | list |
| `image` | string |
| `images` | list |
| `price_lowest_yen` | integer |
| `price_text` | string |
| `price_highest_yen` | integer |
| `msrp_yen` | null |
| `release_date` | string |
| `rating` | float |
| `review_count` | integer |
| `bbs_count` | integer |
| `ranking_position` | integer |
| `ranking_total` | integer |
| `shop_count` | integer |
| `specs` | object |
| `spec_summary_tags` | list |
| `price_history` | null |
| `maker_site_url` | string |
| `variants` | list |
| `reviews` | list |
| `shops` | list |
| `is_ad` | boolean |
| `scraped_at` | string |

---

[← All scrapers](../../README.md)
