# Foodland SA Scraper

Scrape Foodland SA online grocery shops, including Klose's, Freeling, Naracoorte and IGA-run stores. Search by keyword, category, shop or URL. Extract shelf prices, original prices, savings, unit prices, brands, categories, tags, product images and store details.

**[Open Foodland SA Scraper on Apify](https://apify.com/abotapi-labs/foodland-sa-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~foodland-sa-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "shops": ["klose", "north-adelaide"], "searchTerms": ["milk"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "AU"}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `shops` | array | Online shops |
| `searchTerms` | array | Search terms |
| `categories` | array | Categories to browse |
| `onSpecialOnly` | boolean | Only specials |
| `minPrice` | number | Minimum price (AUD) |
| `maxPrice` | number | Maximum price (AUD) |
| `sortBy` | string | Sort results by |
| `urls` | array | Foodland store and shop links |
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

Full details on the [scraper page](https://apify.com/abotapi-labs/foodland-sa-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `row_key` | string |
| `shop_key` | string |
| `shop_name` | string |
| `shop_platform` | string |
| `online_shop_url` | string |
| `shop_host` | string |
| `product_id` | string |
| `sku` | null |
| `line_id` | string |
| `slug` | string |
| `product_url` | string |
| `name` | string |
| `brand` | null |
| `description` | null |
| `image_url` | string |
| `images` | null |
| `pack_size` | string |
| `sold_by` | string |
| `unit_of_measure` | string |
| `currency` | string |
| `price` | float |
| `was_price` | integer |
| `save_amount` | float |
| `unit_price` | string |
| `price_source` | string |
| `on_sale` | boolean |
| `promotions` | list |
| `promo_end_date` | null |
| `available` | boolean |
| `categories` | null |
| `category_breadcrumb` | null |
| `tags` | list |
| `ingredients` | null |
| `nutrition` | null |
| `source_query` | string |
| `source_category` | null |
| `search_position` | integer |
| `detail_fetched` | boolean |
| `scraped_at` | string |
| `store_id` | string |

---

[← All scrapers](../../README.md)
