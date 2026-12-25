# Ruparupa Scraper

Scrape Ruparupa (ruparupa.com) furniture, home, appliance and lifestyle products by keyword, category or URL. Extract list and sale prices, discounts, stock availability, delivery options, specifications, variants, store details and customer reviews.

**[Open Ruparupa Scraper on Apify](https://apify.com/abotapi-labs/ruparupa-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~ruparupa-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["sepatu"], "sortBy": "relevance", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search terms |
| `categories` | array | Categories or brands |
| `minPrice` | number | Minimum price (IDR) |
| `maxPrice` | number | Maximum price (IDR) |
| `sortBy` | string | Sort results by |
| `inStockOnly` | boolean | In stock only |
| `urls` | array | Ruparupa links |
| `fetchDetails` | boolean | Fetch full product details |
| `maxReviews` | integer | Reviews per product |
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

Full details on the [scraper page](https://apify.com/abotapi-labs/ruparupa-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `product_id` | string |
| `sku` | string |
| `name` | string |
| `name_sap` | string |
| `gtin` | string |
| `listing_url` | string |
| `brand` | string |
| `supplier` | string |
| `category_path` | string |
| `category_url` | string |
| `categories` | list |
| `tags` | list |
| `color` | string |
| `color_hex` | string |
| `price` | integer |
| `special_price` | null |
| `selling_price` | integer |
| `currency` | string |
| `promo_price` | null |
| `flash_sale_price` | null |
| `flash_sale_ends_at` | null |
| `is_flashsale` | boolean |
| `member_tier_prices` | null |
| `discount` | integer |
| `price_segment` | string |
| `label` | string |
| `is_in_stock` | boolean |
| `is_limited_stock` | boolean |
| `is_instant_delivery` | boolean |
| `delivery_methods` | list |
| `express_courier_ids` | list |
| `express_courier_providers` | list |
| `available_cities` | list |
| `available_provinces` | list |
| `store_names` | list |
| `review_score` | integer |
| `review_rating` | integer |
| `review_count` | integer |
| `review_image_count` | integer |
| `review_last_updated` | string |

---

[← All scrapers](../../README.md)
