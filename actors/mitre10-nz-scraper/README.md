# Mitre 10 NZ Scraper

Scrape Mitre 10 New Zealand (mitre10.co.nz) hardware, tools, garden and building products by keyword or URL. Extract product names, prices, specials, stock availability and customer reviews. Supports product, category and search URLs for price monitoring and retail research.

**[Open Mitre 10 NZ Scraper on Apify](https://apify.com/abotapi-labs/mitre10-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~mitre10-nz-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "queries": ["drill"], "sortBy": "best-match", "maxReviewsPerProduct": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `queries` | array | Search keywords |
| `sortBy` | string | Sort results by |
| `brands` | array | Brand filter |
| `categories` | array | Category codes |
| `minPrice` | integer | Minimum price (KRW) |
| `maxPrice` | integer | Maximum price (KRW) |
| `urls` | array | Product or search links |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch customer reviews |
| `maxReviewsPerProduct` | integer | Max reviews per product |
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

Full details on the [scraper page](https://apify.com/abotapi-labs/mitre10-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `code` | string |
| `name` | string |
| `headline` | string |
| `brand` | string |
| `brandCode` | string |
| `url` | string |
| `status` | string |
| `itemType` | string |
| `unit` | string |
| `netContent` | integer |
| `netContentUom` | string |
| `size` | null |
| `colour` | null |
| `supplierColour` | null |
| `materials` | list |
| `numberOfVariants` | integer |
| `images` | list |
| `imageUrl` | string |
| `breadcrumb` | list |
| `categoryCode` | string |
| `availableNationwide` | boolean |
| `readilyAvailable` | boolean |
| `clickAndCollect` | boolean |
| `homeDelivery` | boolean |
| `storesWithStockCount` | integer |
| `dangerousGood` | boolean |
| `blacklisted` | boolean |
| `essential` | null |
| `shelfStartDate` | string |
| `dimensions` | object |
| `dimensionUom` | string |
| `weightUom` | string |
| `price` | integer |
| `listedPriceSource` | string |
| `hasPrice` | boolean |
| `promoOfferId` | string |
| `promoStart` | string |
| `promoEnd` | string |
| `searchPageId` | string |

---

[← All scrapers](../../README.md)
