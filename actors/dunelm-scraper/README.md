# Dunelm Scraper

Scrape Dunelm (dunelm.com) home and furniture products in the UK: prices, original prices, discounts, stock, every colour and size SKU, ratings, reviews, categories, images and delivery flags. Search by keyword or paste search, category and product links.

**[Open Dunelm Scraper on Apify](https://apify.com/abotapi/dunelm-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~dunelm-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["curtains"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "maxResults": 10, "maxReviews": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `searchQuery` | string | Search query (alias of Search keywords |
| `sortBy` | string | Sort by |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `minRating` | number | Minimum rating |
| `onSaleOnly` | boolean | On sale only |
| `colourGroup` | string | Colour group |
| `facetFilters` | array | Other filters |
| `urls` | array | Links to read |
| `startUrls` | array | Start URLs (alias of Links to read) |
| `fetchDetails` | boolean | Fetch product details |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxResults` | integer | Max results (alias of Max items) |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `maxReviews` | integer | Max reviews per product |
| `proxy` | object | Proxy configuration |
| `proxyConfiguration` | object | Proxy configuration (alias) |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `chatBotToken` | string | Telegram bot token |
| `chatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/dunelm-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `productId` | string |
| `sku` | string |
| `url` | string |
| `productUrl` | string |
| `name` | string |
| `brand` | string |
| `department` | string |
| `type` | string |
| `skuType` | string |
| `category` | string |
| `categoryPath` | list |
| `breadcrumbs` | list |
| `price` | integer |
| `originalPrice` | null |
| `priceRangeMin` | integer |
| `priceRangeMax` | integer |
| `discountPercent` | null |
| `currency` | string |
| `inStock` | boolean |
| `rating` | float |
| `reviewCount` | integer |
| `reviews` | list |
| `image` | string |
| `images` | list |
| `colours` | list |
| `colourGroup` | string |
| `skuCount` | integer |
| `skus` | list |
| `skuName` | string |
| `skuOptions` | object |
| `options` | object |
| `description` | string |
| `features` | list |
| `facets` | object |
| `consciousChoice` | list |
| `supplierID` | string |
| `isBundle` | boolean |
| `sticker` | null |
| `clickAndCollect` | boolean |

---

[← All scrapers](../../README.md)
