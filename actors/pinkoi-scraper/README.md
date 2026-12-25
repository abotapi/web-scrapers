# Pinkoi Scraper

Scrape Pinkoi (pinkoi.com) design marketplace products across Taiwan, Hong Kong, Japan, Thailand and Korea: prices, discounts, shop details, ratings, badges, shipping and category counts. Search by keyword, category, shop or location, or paste search, shop, category and product links.

**[Open Pinkoi Scraper on Apify](https://apify.com/abotapi/pinkoi-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~pinkoi-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["tote"], "language": "tw", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `language` | string | Language |
| `category` | string | Category |
| `subcategory` | string | Subcategory |
| `shops` | array | Shops |
| `shopIds` | array | Shop ids (alias of Shops) |
| `locations` | array | Shop locations |
| `characteristics` | array | Product characteristics |
| `freeShippingTo` | string | Free shipping to |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `minRating` | number | Minimum rating |
| `onSaleOnly` | boolean | On sale only |
| `includeSponsored` | boolean | Include sponsored products |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Add price range and shop-currency pric |
| `includeReviews` | boolean | Add product reviews |
| `maxReviews` | integer | Max reviews per product |
| `includeFacets` | boolean | Add category counts to every row |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/pinkoi-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `product_id` | string |
| `url` | string |
| `title` | string |
| `name` | string |
| `short_description` | string |
| `shop_id` | string |
| `shop_name` | string |
| `image_url` | string |
| `currency` | string |
| `currency_symbol` | string |
| `price` | integer |
| `original_price` | integer |
| `site_price` | integer |
| `site_original_price` | integer |
| `site_currency` | string |
| `min_price` | integer |
| `max_price` | integer |
| `origin_price` | integer |
| `origin_currency` | string |
| `origin_currency_symbol` | string |
| `original_min_price` | integer |
| `original_max_price` | integer |
| `on_sale` | boolean |
| `discount` | integer |
| `discount_percent` | integer |
| `discount_transformed` | float |
| `discount_original` | integer |
| `discount_ended` | integer |
| `discount_ends_at` | string |
| `available_variation` | null |
| `free_shipping` | boolean |
| `free_shipping_geo` | list |
| `category_id` | integer |
| `subcategory_id` | integer |
| `classification` | list |
| `characteristic` | list |
| `feature_badges` | list |
| `promo_badges` | list |
| `promo_badge` | object |

---

[← All scrapers](../../README.md)
