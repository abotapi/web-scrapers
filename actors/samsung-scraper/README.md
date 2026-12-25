# Samsung Brazil Scraper

Scrape Samsung Brazil (shop.samsung.com/br) phones, TVs, appliances and computers. Extract prices, list prices, installments, stock, EANs, specifications, images, colors and categories. Search by keyword, category, brand or URL, including product and sitemap links.

**[Open Samsung Brazil Scraper on Apify](https://apify.com/abotapi/samsung-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~samsung-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["galaxy"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "maxResults": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `categories` | array | Categories |
| `brands` | array | Brands |
| `sortBy` | string | Sort by |
| `minPrice` | number | Minimum price (BRL) |
| `maxPrice` | number | Maximum price (BRL) |
| `minDiscount` | integer | Minimum discount (%) |
| `inStockOnly` | boolean | In stock only |
| `onSaleOnly` | boolean | On sale only |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Read the product page too |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `search` | string | Search keyword (alias) |
| `category` | string | Category (alias) |
| `maxResults` | integer | Max results (alias) |
| `requestDelaySecs` | number | Request delay (seconds) |
| `historyStoreName` | string | History name (alias) |
| `includeCategorySummary` | boolean | Add a summary row per category |
| `onlyChanges` | boolean | Only changed rows (alias) |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products already returned by earl |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/samsung-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `id` | string |
| `market` | string |
| `currency` | string |
| `productId` | string |
| `productName` | string |
| `productTitle` | null |
| `productReference` | null |
| `linkText` | string |
| `url` | string |
| `brand` | string |
| `brandId` | integer |
| `description` | string |
| `metaTagDescription` | null |
| `categories` | list |
| `categoryId` | string |
| `categoriesIds` | list |
| `categoryTree` | list |
| `releaseDate` | integer |
| `clusterHighlights` | list |
| `productClusters` | list |
| `specifications` | list |
| `properties` | list |
| `skuSpecifications` | list |
| `itemId` | string |
| `skuName` | string |
| `nameComplete` | string |
| `complementName` | string |
| `referenceId` | string |
| `ean` | string |
| `measurementUnit` | string |
| `unitMultiplier` | integer |
| `images` | list |
| `imageUrl` | string |
| `videos` | list |
| `color` | string |
| `memory` | string |
| `isKit` | boolean |
| `variants` | list |
| `sellerId` | string |

---

[← All scrapers](../../README.md)
