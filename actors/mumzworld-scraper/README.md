# Mumzworld Scraper

Scrape Mumzworld baby, kids and maternity products across the UAE, Saudi Arabia, Kuwait, Qatar, Bahrain and Oman in English or Arabic: prices per currency, sale prices, stock, variants, ratings and customer reviews. Search by keyword or paste category, brand or product links.

**[Open Mumzworld Scraper on Apify](https://apify.com/abotapi/mumzworld-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~mumzworld-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["stroller"], "market": "AE", "language": "en", "sortBy": "relevance", "maxReviews": 10, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `urls` | array | Links to read |
| `market` | string | Market |
| `language` | string | Language |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `ageGroups` | array | Age groups |
| `onSaleOnly` | boolean | On sale only |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch customer reviews |
| `maxReviews` | integer | Max reviews per product |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `maxItems` | integer | Max items |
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

Full details on the [scraper page](https://apify.com/abotapi/mumzworld-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `productId` | string |
| `sku` | string |
| `skus` | list |
| `name` | string |
| `nameAlternateLanguage` | string |
| `brand` | string |
| `brandId` | string |
| `url` | string |
| `market` | string |
| `language` | string |
| `currency` | string |
| `price` | integer |
| `priceMax` | null |
| `originalPrice` | integer |
| `discountPercent` | float |
| `isOnSale` | boolean |
| `priceFormatted` | string |
| `originalPriceFormatted` | string |
| `pricesByCurrency` | object |
| `specialPriceFrom` | string |
| `specialPriceTo` | string |
| `inStock` | boolean |
| `availableInMarket` | boolean |
| `lowStockQuantity` | null |
| `maxSaleQuantity` | integer |
| `productType` | string |
| `categories` | list |
| `categoryPath` | string |
| `categoryPaths` | list |
| `categoryIds` | list |
| `collections` | list |
| `collectionSlugs` | list |
| `ageGroups` | list |
| `gender` | string |
| `colors` | list |
| `attributes` | null |
| `image` | string |
| `images` | list |
| `variantCount` | integer |

---

[← All scrapers](../../README.md)
