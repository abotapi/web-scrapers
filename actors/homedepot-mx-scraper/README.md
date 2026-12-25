# Home Depot Mexico Scraper

Scrape The Home Depot Mexico (homedepot.com.mx) products: MXN price, list price, discount, store and online stock, brand, SKU, promotions, delivery time, ratings, images and manuals. Search by keyword, walk departments or paste links; optional specs, UPC and aisle, plus price change tracking.

**[Open Home Depot Mexico Scraper on Apify](https://apify.com/abotapi/homedepot-mx-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~homedepot-mx-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["taladro"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `departments` | array | Departments |
| `sortBy` | string | Sort |
| `brands` | array | Brands (optional) |
| `minPrice` | number | Min price (MXN) |
| `maxPrice` | number | Max price (MXN) |
| `minRating` | number | Min rating |
| `onlyOffers` | boolean | Only products on offer |
| `inStockOnly` | boolean | Only products in stock |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Product details (model, order limits,  |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword, department or l |
| `proxy` | object | Proxy configuration |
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

Full details on the [scraper page](https://apify.com/abotapi/homedepot-mx-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `productId` | string |
| `itemId` | string |
| `parentId` | string |
| `sku` | string |
| `name` | string |
| `brand` | string |
| `description` | string |
| `url` | string |
| `price` | integer |
| `listPrice` | null |
| `discountPercent` | null |
| `currency` | string |
| `inStock` | boolean |
| `storeStock` | integer |
| `onlineStock` | integer |
| `storeId` | string |
| `buyable` | boolean |
| `buyableAtStore` | boolean |
| `fulfillmentType` | string |
| `deliveryLeadTimeDays` | integer |
| `sameDayDelivery` | null |
| `promotions` | list |
| `rating` | integer |
| `reviewCount` | integer |
| `recommendationCount` | integer |
| `color` | string |
| `unitOfMeasure` | string |
| `categoryIds` | list |
| `imageUrl` | string |
| `images` | list |
| `documents` | list |
| `productType` | string |
| `position` | integer |
| `page` | integer |
| `query` | string |
| `sourceUrl` | string |
| `scrapedAt` | string |
| `detail` | null |

---

[← All scrapers](../../README.md)
