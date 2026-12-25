# Sainsbury's Scraper

Scrape Sainsbury's (sainsburys.co.uk) groceries by keyword: prices, unit prices, Nectar offers, promotions, availability, EANs, image galleries, descriptions, labels and health data. Paste search, product or feature links too. Category, promotion and offers pages are not available at the moment.

**[Open Sainsbury's Scraper on Apify](https://apify.com/abotapi/sainsburys-co-uk-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~sainsburys-co-uk-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["milk"], "sortBy": "relevance", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `categories` | array | Category numbers |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `allergyFilters` | array | Allergy and intolerance filters |
| `dietFilters` | array | Dietary and lifestyle filters |
| `newIn` | boolean | New in only |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `minRating` | number | Minimum rating |
| `onlyOffers` | boolean | Offers and Nectar prices only |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Fetch product details |
| `fetchProductPage` | boolean | Fetch ingredients and nutrition (produ |
| `maxReviews` | integer | Customer reviews per product |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword, category or lin |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products delivered before |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |
| `start_urls` | array | Start URLs (alias of Links) |
| `search_terms` | array | Search terms (alias of Search keywords |
| `max_items_per_url` | integer | Max items per URL (alias) |
| `scrape_additional_data` | boolean | Scrape additional data (alias) |
| `sortSearchBy` | string | Sort search by (alias) |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/sainsburys-co-uk-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `product_uid` | string |
| `sainId` | string |
| `eans` | list |
| `name` | string |
| `brand` | string |
| `full_url` | string |
| `image` | string |
| `images` | list |
| `assets` | object |
| `price` | float |
| `currency` | string |
| `retail_price` | object |
| `unit_price` | object |
| `original_unit_price` | object |
| `is_available` | boolean |
| `promotions` | list |
| `labels` | list |
| `badges` | list |
| `reviews` | object |
| `categories` | list |
| `breadcrumbs` | null |
| `category_tree` | null |
| `description` | list |
| `short_description` | string |
| `important_information` | list |
| `health_classification` | object |
| `hfss_restriction` | list |
| `is_alcoholic` | boolean |
| `product_type` | string |
| `is_spotlight` | boolean |
| `is_intolerant` | boolean |
| `is_mhra` | boolean |
| `not_for_eu` | boolean |
| `ingredients` | null |
| `nutrition` | null |
| `dietary_info` | null |
| `storage` | null |
| `origin` | null |
| `manufacturer` | null |

---

[← All scrapers](../../README.md)
