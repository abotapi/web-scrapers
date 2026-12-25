# Cainz Scraper

Scrape Cainz (cainz.com) home-improvement and household products in Japan: prices in yen, sale flags, stock, JAN barcodes, specifications, ratings, variations, images, category paths and supplier codes. Read categories by name or code, or paste category, product, home page and campaign links.

**[Open Cainz Scraper on Apify](https://apify.com/abotapi/cainz-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~cainz-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "categories": ["4116"], "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `categories` | array | Categories (names or codes) |
| `brands` | array | Brands |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `minRating` | number | Minimum rating |
| `onSaleOnly` | boolean | On sale only |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Fetch product details |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per category or link |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Exclude already delivered products |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/cainz-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `product_id` | string |
| `product_name` | string |
| `product_url` | string |
| `category_id` | string |
| `category_name` | string |
| `category_breadcrumb` | list |
| `department_code` | string |
| `line_code` | string |
| `class_code` | string |
| `description` | null |
| `supplier_code` | string |
| `supplier_name` | string |
| `brand_name` | null |
| `sku` | string |
| `jan_code_gtin` | string |
| `price` | integer |
| `price_currency` | string |
| `is_on_sale` | boolean |
| `availability_status` | string |
| `store_code` | string |
| `stock_status` | string |
| `stock_status_updated_at` | string |
| `image_url` | string |
| `image_urls` | list |
| `variation_id` | string |
| `variation_label` | string |
| `variation_options` | list |
| `variant_product_ids` | list |
| `review_score` | integer |
| `review_total_reviews` | integer |
| `review_stars` | integer |
| `origin_country_code` | string |
| `product_name_kanji` | string |
| `product_name_katakana` | string |
| `sales_start_date` | null |
| `sales_end_date` | null |
| `consumption_tax_rate` | integer |
| `consumption_tax_category` | string |
| `wappens_badges` | list |

---

[← All scrapers](../../README.md)
