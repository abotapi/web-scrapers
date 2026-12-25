# Indigo Scraper

Scrape Indigo (indigo.ca) products: prices, compare-at prices, availability, stock, formats and editions, authors, ISBNs, series, publisher, page counts, categories, ratings, review counts and image galleries. Search by keyword or collection, or paste product, collection and search links.

**[Open Indigo Scraper on Apify](https://apify.com/abotapi/indigo-ca-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~indigo-ca-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["harry potter"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "CA"}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `collections` | array | Collections |
| `sortBy` | string | Sort by |
| `formats` | array | Formats |
| `languages` | array | Languages |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `minRating` | number | Minimum rating |
| `onlyInStock` | boolean | In stock only |
| `onlyOnSale` | boolean | On sale only |
| `facetFilters` | array | Other site filters |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Fetch product details |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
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
| `keywords` | array | Keywords (alias) |
| `sort` | string | Sort (alias) |
| `language` | string | Language (alias) |
| `inStockOnlineOnly` | boolean | In stock online only (alias) |
| `fetchAll` | boolean | Fetch whole catalogue |
| `includeDescription` | boolean | Include description |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/indigo-ca-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `productId` | string |
| `variantId` | string |
| `handle` | string |
| `url` | string |
| `title` | string |
| `format` | string |
| `authors` | list |
| `illustrators` | list |
| `contributorIds` | list |
| `isbn13` | string |
| `isbn10` | string |
| `upc` | string |
| `sku` | string |
| `price` | float |
| `compareAtPrice` | null |
| `currency` | string |
| `availability` | string |
| `availableForSale` | boolean |
| `inventoryATS` | integer |
| `inventoryPolicy` | string |
| `availableInStores` | list |
| `storesInStockCount` | integer |
| `variantPromotion` | list |
| `publisher` | string |
| `imprint` | string |
| `language` | string |
| `pageCount` | integer |
| `releaseDate` | string |
| `creationDate` | string |
| `seriesId` | string |
| `seriesName` | string |
| `seriesPosition` | integer |
| `productType` | string |
| `brand` | null |
| `merchCategoryId` | string |
| `merchCategoryDesc` | string |
| `layoutModuleDesc` | string |
| `browseCategoryIds` | list |
| `collections` | list |

---

[← All scrapers](../../README.md)
