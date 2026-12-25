# Jarir Bookstore Scraper

Scrape Jarir Bookstore (jarir.com) across Saudi Arabia, UAE, Kuwait, Qatar and Bahrain in English or Arabic. Extract electronics, books, computers and office supplies with prices, discounts, stock, specifications, variants and expert reviews. Search by keyword, category or URL.

**[Open Jarir Bookstore Scraper on Apify](https://apify.com/abotapi/jarir-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~jarir-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["iphone"], "categories": ["1008"], "market": "SA", "language": "en", "sortBy": "relevance", "maxReviews": 10, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `categories` | array | Categories |
| `urls` | array | Links to read |
| `market` | string | Market |
| `language` | string | Language |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch reviews |
| `maxReviews` | integer | Max reviews per product |
| `maxItemsPerSearch` | integer | Max items per keyword, category or lin |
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

Full details on the [scraper page](https://apify.com/abotapi/jarir-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `productId` | string |
| `sku` | string |
| `name` | string |
| `shortName` | string |
| `brand` | string |
| `model` | string |
| `mpn` | string |
| `barcode` | string |
| `barcodes` | list |
| `itemNumber` | string |
| `url` | string |
| `market` | string |
| `language` | string |
| `currency` | string |
| `price` | integer |
| `originalPrice` | null |
| `priceExVat` | integer |
| `discountPercent` | null |
| `isOnSale` | boolean |
| `specialPriceFrom` | null |
| `specialPriceTo` | null |
| `inStock` | boolean |
| `availability` | string |
| `productType` | string |
| `categories` | list |
| `categoryIds` | list |
| `tags` | list |
| `color` | string |
| `author` | null |
| `isbn` | null |
| `specifications` | object |
| `internationalShipping` | boolean |
| `image` | string |
| `images` | list |
| `videoUrl` | string |
| `description` | null |
| `shortDescription` | string |
| `promoTagline` | string |
| `maxSaleQuantity` | integer |

---

[← All scrapers](../../README.md)
