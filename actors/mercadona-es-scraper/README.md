# Mercadona Scraper

Scrape Mercadona products by delivery-area postal code. Search by keyword or category, or paste product and category URLs. Get local availability, current price, site-calculated price per kg, litre or unit, plus original price and discount when an item is on sale.

**[Open Mercadona Scraper on Apify](https://apify.com/abotapi/mercadona-es-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~mercadona-es-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "postalCode": "28001", "language": "es", "category": "Aceite, vinagre y sal", "searchTerm": "aceite de oliva", "sortBy": "RELEVANCE", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `postalCode` * | string | Postal code |
| `language` | string | Language |
| `category` | string | Category |
| `urls` | array | URLs to scrape |
| `searchTerm` | string | Search keyword |
| `query` | string | Query (alias of Search keyword) |
| `specialsOnly` | boolean | Discounted only |
| `brands` | array | Brands |
| `minPrice` | number | Minimum price (EUR) |
| `maxPrice` | number | Maximum price (EUR) |
| `sortBy` | string | Sort order |
| `fetchDetails` | boolean | Fetch full product detail |
| `maxPages` | integer | Max categories per search |
| `maxItems` | integer | Max products total |
| `proxy` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/mercadona-es-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `productId` | string |
| `slug` | string |
| `name` | string |
| `packaging` | string |
| `categoryPath` | list |
| `category` | string |
| `url` | string |
| `image` | string |
| `price` | integer |
| `currency` | string |
| `previousPrice` | float |
| `discountAmount` | float |
| `discountPercent` | float |
| `isOnSpecial` | boolean |
| `unitPrice` | integer |
| `unitPriceFormat` | string |
| `packageSize` | integer |
| `packageSizeFormat` | string |
| `isPack` | boolean |
| `hasUnitSelector` | boolean |
| `sellingMethod` | integer |
| `taxPercentage` | integer |
| `iva` | null |
| `isApproxSize` | boolean |
| `hasBunchSelector` | boolean |
| `minBunchAmount` | integer |
| `incrementBunchAmount` | integer |
| `drainedWeight` | null |
| `packSize` | null |
| `totalUnits` | null |
| `unitName` | null |
| `priceDecreased` | boolean |
| `onlineAvailable` | boolean |
| `published` | boolean |
| `isWater` | boolean |
| `requiresAgeCheck` | boolean |
| `maxQuantityPerOrder` | integer |
| `isNewArrival` | boolean |
| `status` | null |
| `unavailableFrom` | null |

---

[← All scrapers](../../README.md)
