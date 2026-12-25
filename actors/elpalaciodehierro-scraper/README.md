# El Palacio de Hierro Scraper

Scrape El Palacio de Hierro (elpalaciodehierro.com) products: MXN price, list price, discount, stock units, brand, GTIN, sizes, colours, variants, categories, images and ratings. Search by keyword, walk departments or paste links; optional product details and price change tracking.

**[Open El Palacio de Hierro Scraper on Apify](https://apify.com/abotapi/elpalaciodehierro-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~elpalaciodehierro-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["camisa"], "sortBy": "relevance", "maxReviewsPerProduct": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "MX"}, "changeScope": "all"}'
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
| `fetchReviews` | boolean | Review texts |
| `maxReviewsPerProduct` | integer | Max reviews per product |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `startPage` | integer | Start page |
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

Full details on the [scraper page](https://apify.com/abotapi/elpalaciodehierro-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `productId` | string |
| `variantId` | string |
| `name` | string |
| `brand` | string |
| `url` | string |
| `price` | float |
| `listPrice` | integer |
| `discountPercent` | integer |
| `currency` | string |
| `priceMin` | float |
| `priceMax` | float |
| `inStock` | boolean |
| `stockStatus` | string |
| `stockQuantity` | integer |
| `gtin` | string |
| `sizes` | list |
| `colors` | list |
| `variants` | list |
| `gender` | string |
| `material` | string |
| `fit` | string |
| `collection` | null |
| `description` | string |
| `division` | string |
| `department` | string |
| `categories` | list |
| `categoryIds` | list |
| `categoryPaths` | list |
| `badges` | list |
| `promotions` | list |
| `isOutlet` | boolean |
| `isNew` | boolean |
| `isBestSeller` | boolean |
| `isExclusive` | boolean |
| `isPreorder` | boolean |
| `backorderAllowed` | boolean |
| `productType` | string |
| `imageUrl` | string |
| `images` | list |
| `rating` | null |

---

[← All scrapers](../../README.md)
