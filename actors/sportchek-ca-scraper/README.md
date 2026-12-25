# Sport Chek Scraper

Scrape Sport Chek (sportchek.ca) products by keyword or URL. Extract prices, discounts, sale end dates, colours, sizes, stock availability, descriptions, specifications, categories, ratings, images and store details. Supports search, category, brand, product and store URLs.

**[Open Sport Chek Scraper on Apify](https://apify.com/abotapi/sportchek-ca-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~sportchek-ca-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["running shoes"], "sortBy": "relevance", "storeId": "5133", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "CA"}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `minRating` | number | Minimum rating |
| `facetFilters` | array | Other site filters |
| `storeId` | string | Store number |
| `onlyOnSale` | boolean | On sale only |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Fetch product details |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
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

`*` required

Full details on the [scraper page](https://apify.com/abotapi/sportchek-ca-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `code` | string |
| `title` | string |
| `name` | string |
| `url` | string |
| `canonicalUrl` | string |
| `brand` | string |
| `brandUrl` | string |
| `rating` | float |
| `ratingsCount` | integer |
| `price` | float |
| `wasPrice` | float |
| `priceMax` | float |
| `isOnSale` | boolean |
| `discountPercent` | integer |
| `currency` | string |
| `shortDescription` | string |
| `longDescription` | string |
| `featureBullets` | list |
| `specifications` | list |
| `breadcrumbs` | list |
| `categoryId` | string |
| `categoryName` | string |
| `images` | list |
| `videoList` | null |
| `badges` | list |
| `colours` | list |
| `skuCodes` | list |
| `skus` | list |
| `sizes` | list |
| `availableSizes` | list |
| `width` | list |
| `marketingColour` | list |
| `styleCode` | list |
| `gender` | string |
| `options` | list |
| `sellable` | boolean |
| `isBopisOnly` | boolean |
| `isEcommOnly` | boolean |
| `isUrgentLowStock` | boolean |

---

[← All scrapers](../../README.md)
