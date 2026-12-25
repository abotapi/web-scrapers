# Kaspi.kz Scraper

Scrape Kaspi.kz marketplace products by keyword or URL. Extract product listings, seller offers, prices, delivery options, bonus rewards, instalment pricing, ratings and customer reviews. Supports search and product links for price comparison and market research.

**[Open Kaspi.kz Scraper on Apify](https://apify.com/abotapi/kaspi-kz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~kaspi-kz-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["iphone 15"], "locations": ["Almaty"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "maxReviews": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "KZ"}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `searchQueries` | array | Search queries (alias) |
| `locations` | array | Locations |
| `city` | string | City |
| `category` | array | Category |
| `sortBy` | string | Sort by |
| `minPrice` | integer | Minimum price (KZT) |
| `maxPrice` | integer | Maximum price (KZT) |
| `minRating` | number | Minimum rating |
| `urls` | array | Links to read |
| `startUrls` | array | Start URLs (alias) |
| `fetchDetails` | boolean | Fetch seller offers and reviews |
| `scrapeProductDetails` | boolean | Scrape product details (alias) |
| `scrapeOffers` | boolean | Scrape offers |
| `scrapeReviews` | boolean | Scrape reviews |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `maxReviews` | integer | Max reviews per product |
| `discoverMerchants` | boolean | Discover sellers (merchant profiles) |
| `scrapeMerchants` | boolean | Scrape merchants (alias) |
| `proxy` | object | Proxy configuration |
| `proxyConfiguration` | object | Proxy configuration (alias) |
| `excludeAlreadyDelivered` | boolean | Skip products and seller profiles deli |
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

Full details on the [scraper page](https://apify.com/abotapi/kaspi-kz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `id` | string |
| `productId` | string |
| `title` | string |
| `name` | string |
| `brand` | string |
| `isBrandOfficialPartner` | boolean |
| `brandOfficialPartner` | boolean |
| `category` | string |
| `categoryCode` | string |
| `categoryId` | string |
| `categoryPath` | list |
| `breadcrumbs` | list |
| `price` | integer |
| `salePrice` | integer |
| `originalPrice` | null |
| `priceFormatted` | string |
| `priceMinusBonus` | integer |
| `priceWithBonus` | integer |
| `bonusAmount` | integer |
| `bonusKzt` | integer |
| `currency` | string |
| `creditMonthlyPrice` | integer |
| `monthlyInstallmentAmount` | integer |
| `monthlyInstallment` | object |
| `installmentMonths` | integer |
| `loanAvailable` | boolean |
| `inStock` | boolean |
| `stockCount` | integer |
| `deliveryDuration` | string |
| `city` | string |
| `cityId` | string |
| `cityName` | string |
| `image` | string |
| `images` | list |
| `galleryImages` | list |
| `rating` | float |
| `avgRating` | float |
| `reviewsQuantity` | integer |
| `reviewsCount` | integer |

---

[← All scrapers](../../README.md)
