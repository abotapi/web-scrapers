# Canadian Tire Scraper

Scrape Canadian Tire (canadiantire.ca) products by keyword, category or URL. Extract prices, sale prices, ratings, specifications, images, fulfilment options and stock availability. Supports incremental tracking (NEW, UPDATED, REAPPEARED, EXPIRED), resume and MCP export.

**[Open Canadian Tire Scraper on Apify](https://apify.com/abotapi/canadian-tire-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~canadian-tire-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["drill"], "sortBy": "relevance", "minRating": "any", "language": "en", "storeId": "452", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `onSaleOnly` | boolean | On sale only |
| `inStockAtStoreOnly` | boolean | In stock at my store only |
| `minRating` | string | Minimum customer rating |
| `minPrice` | integer | Minimum price (CAD) |
| `maxPrice` | integer | Maximum price (CAD) |
| `urls` | array | Links to read |
| `startUrls` | array | Links (alias of Links to read) |
| `fetchDetails` | boolean | Fetch product details |
| `deepSearch` | boolean | Deep search (alias of Fetch product de |
| `language` | string | Language |
| `storeId` | string | Store number |
| `store` | string | Store (alias of Store number) |
| `maxPages` | integer | Max result pages per keyword or link |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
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

Full details on the [scraper page](https://apify.com/abotapi/canadian-tire-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `searchQuery` | string |
| `categoryId` | null |
| `sourceUrl` | string |
| `page` | integer |
| `resultCount` | integer |
| `facets` | list |
| `sortBy` | list |
| `inStockAtMyStore` | boolean |
| `saleItem` | boolean |
| `autoCorrectQuery` | null |
| `didYouMean` | null |
| `similarProducts` | null |
| `pagination` | object |
| `breadcrumbList` | list |

---

[← All scrapers](../../README.md)
