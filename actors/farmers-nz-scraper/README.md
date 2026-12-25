# Farmers NZ Scraper

Scrape Farmers New Zealand (farmers.co.nz) products across beauty, home, clothing, furniture and electronics. Search by keyword, product URL or category link. Extract product names, brands, prices, stock availability and detailed product information for price comparison and market research.

**[Open Farmers NZ Scraper on Apify](https://apify.com/abotapi-labs/farmers-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~farmers-nz-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "queries": ["pan"], "sortBy": "best-match", "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["UNBLOCKER"]}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `queries` | array | Search keywords |
| `sortBy` | string | Sort results by |
| `minPrice` | integer | Minimum price (NZD) |
| `maxPrice` | integer | Maximum price (NZD) |
| `urls` | array | Product or search links |
| `fetchDetails` | boolean | Fetch product details |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per search |
| `proxy` | object | Proxy configuration |
| `changeScope` | string | Change scope |
| `compactUpdates` | boolean | Compact updated rows |
| `expireAfterMissedScans` | integer | Scans before a product is expired |
| `excludeAlreadyDelivered` | boolean | Skip already-delivered products |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi-labs/farmers-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `code` | string |
| `sku` | string |
| `name` | string |
| `url` | string |
| `brand` | string |
| `currency` | string |
| `price` | float |
| `stockStatus` | string |
| `onSale` | boolean |
| `description` | string |
| `imageUrl` | string |
| `images` | list |
| `categoryPath` | string |
| `keyword` | string |
| `position` | integer |
| `searchTotal` | integer |
| `scrapedAt` | string |
| `detailFetched` | boolean |
| `reviews` | null |
| `reviewsCollected` | null |
| `reviewsTotal` | null |
| `reviewsFetched` | boolean |
| `changeType` | null |
| `changedFields` | null |
| `firstSeenAt` | null |
| `lastChangedAt` | null |
| `listedAt` | null |
| `sourceUrl` | null |
| `gtin` | string |

---

[← All scrapers](../../README.md)
