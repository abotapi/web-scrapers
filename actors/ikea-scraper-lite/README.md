# IKEA Scraper Lite

Scrape IKEA products across 50+ markets. Extract names, prices, currencies, ratings, full reviews, colours, dimensions, images, categories, variants, badges and store availability. Supports search, category, item-number and URL inputs with filters and sorting.

**[Open IKEA Scraper Lite on Apify](https://apify.com/abotapi/ikea-scraper-lite?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~ikea-scraper-lite/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "market": "us/en", "searchTerms": ["bookcase"], "sortBy": "RELEVANCE", "specialsCategory": "none", "maxReviews": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `market` | string | Market and language |
| `searchTerms` | array | Search terms |
| `sortBy` | string | Sort by |
| `productIds` | array | Item numbers |
| `urls` | array | URLs |
| `categories` | array | Category links or ids (legacy) |
| `minPrice` | integer | Min price |
| `maxPrice` | integer | Max price |
| `minRating` | integer | Min rating |
| `inStockOnly` | boolean | In stock only |
| `containsKeyword` | string | Contains keyword |
| `specialsCategory` | string | Specials |
| `filters` | object | Facet filters |
| `fetchDetails` | boolean | Fetch full description & reviews |
| `maxReviews` | integer | Max reviews per product |
| `includeAvailability` | boolean | Include store availability |
| `storeIds` | array | Store IDs or names (optional) |
| `deliveryPostcode` | string | Delivery postcode (optional) |
| `maxItems` | integer | Max products |
| `readProductsAtOnce` | integer | Read products at once |
| `maxPages` | integer | Max pages per input |
| `proxy` | object | Proxy |
| `baselineDatasetId` | string | Start from an existing dataset (option |
| `earlierHistoryStoreId` | string | Continue from the IKEA Scraper's histo |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact update rows (incremental mode  |
| `expireAfterMissedScans` | integer | Expire after N missed full scans (incr |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |
| `keyword` | string | Keyword (alias of Search terms) |
| `local_code` | string | Locale code (alias of Market) |
| `sortOrder` | string | Sort order (alias of Sort by) |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/ikea-scraper-lite?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `id` | string |
| `itemNo` | string |
| `itemNoGlobal` | string |
| `itemType` | string |
| `name` | string |
| `typeName` | string |
| `description` | string |
| `url` | string |
| `price` | integer |
| `currency` | string |
| `priceFormatted` | string |
| `priceDiscount` | null |
| `priceTag` | string |
| `onSale` | boolean |
| `isOnSpecial` | boolean |
| `wasPrice` | integer |
| `wasPriceFormatted` | string |
| `savingsAmount` | integer |
| `discountPercent` | integer |
| `specialsLabel` | string |
| `isBreathTaking` | boolean |
| `priceValidFrom` | string |
| `priceValidTo` | string |
| `ratingValue` | float |
| `ratingCount` | integer |
| `color` | string |
| `colors` | list |
| `measurementText` | string |
| `width` | float |
| `depth` | integer |
| `height` | float |
| `measurementUnit` | string |
| `categoryPath` | list |
| `ancestorCategories` | list |
| `categoryClass` | string |
| `businessStructure` | object |
| `badge` | string |
| `badgeType` | string |
| `isBestseller` | boolean |

---

[← All scrapers](../../README.md)
