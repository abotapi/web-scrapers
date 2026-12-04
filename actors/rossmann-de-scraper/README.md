# ROSSMANN Scraper

Scrape ROSSMANN (rossmann.de) drugstore products by keyword, category, special offers or URL. Extract current and original prices, discounts, unit prices, brands, stock, promo badges, full customer reviews and rating breakdowns. Supports Angebote and online-only deals.

**[Open ROSSMANN Scraper on Apify](https://apify.com/abotapi/rossmann-de-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~rossmann-de-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerm": "nivea duschgel", "sortBy": "RELEVANCE", "maxReviewsPerProduct": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all", "maxResults": 10, "country": "de"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerm` | string | Search keyword |
| `category` | string | Category (code, name or URL) |
| `specialsCategory` | string | Specials category |
| `brands` | array | Brands |
| `minRating` | integer | Minimum rating |
| `sortBy` | string | Sort order |
| `urls` | array | URLs to scrape |
| `fetchDetails` | boolean | Fetch full product detail |
| `fetchReviews` | boolean | Fetch reviews |
| `maxReviewsPerProduct` | integer | Max reviews per product |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max products total |
| `proxy` | object | Proxy configuration |
| `changeScope` | string | Change scope (incremental mode only) |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Expire after N missed scans (increment |
| `searchQuery` | string | Search query (alias) |
| `categoryUrl` | string | Category URL (alias) |
| `maxResults` | integer | Max results (alias) |
| `proxyConfiguration` | object | Proxy configuration (alias) |
| `country` | string | Country |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/rossmann-de-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `productId` | string |
| `ean` | string |
| `sku` | string |
| `name` | string |
| `brand` | string |
| `url` | string |
| `price` | null |
| `currency` | null |
| `originalPrice` | null |
| `originalPriceCurrency` | null |
| `discountAmount` | null |
| `discountPercent` | null |
| `promotionLabel` | null |
| `isOnSpecial` | boolean |
| `badges` | list |
| `disruptors` | list |
| `unitPrice` | null |
| `unitPriceCurrency` | null |
| `unitPriceUnit` | null |
| `unitPriceBasisSize` | null |
| `packagingAmount` | null |
| `packagingUnit` | null |
| `rating` | float |
| `reviewCount` | integer |
| `isRateable` | boolean |
| `image` | string |
| `imageAlt` | string |
| `stockLevelStatus` | null |
| `salesChannel` | null |
| `hasPriceHidden` | null |
| `minOrderAmount` | integer |
| `maxOrderAmount` | null |
| `orderIncrement` | null |
| `variants` | list |
| `legalNotes` | list |
| `reviews` | object |
| `productName` | string |
| `inStock` | null |
| `imageUrl` | string |
| `category` | null |

---

[← All scrapers](../../README.md)
