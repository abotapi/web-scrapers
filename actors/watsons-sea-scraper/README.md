# Watsons Scraper

Scrape Watsons health and beauty(WatsonsHealthandBeauty) products across Malaysia, Taiwan and the Philippines. Extract prices, discounts, original prices, stock availability, ratings and customer reviews. Includes store locator data and local currency prices (MYR, TWD, PHP).

**[Open Watsons Scraper on Apify](https://apify.com/abotapi-labs/watsons-sea-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~watsons-sea-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "market": "my", "searchQueries": ["vitamin c"], "sort": "relevance", "storeCity": "kuala lumpur", "maxItems": 10, "maxReviews": 10, "proxyConfiguration": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `market` | string | Market |
| `searchQueries` | array | Search keywords |
| `categoryCodes` | array | Category codes |
| `sort` | string | Sort |
| `urls` | array | Links |
| `storeCity` | string | Store location - city name |
| `storeLatitude` | string | Store location - latitude |
| `storeLongitude` | string | Store location - longitude |
| `storeAccuracyKm` | integer | Store search radius (km) |
| `maxItems` | integer | Max items |
| `fetchDetails` | boolean | Fetch product details |
| `maxReviews` | integer | Max reviews per product |
| `proxyConfiguration` | object | Proxy configuration |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED |
| `compactUpdates` | boolean | Compact UPDATED rows |
| `excludeAlreadyDelivered` | boolean | Exclude already-delivered rows |
| `changeScope` | string | What counts as a change (incremental m |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi-labs/watsons-sea-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `market` | string |
| `marketLabel` | string |
| `currency` | string |
| `productId` | string |
| `title` | string |
| `url` | string |
| `price` | integer |
| `priceFormatted` | string |
| `onSale` | boolean |
| `inStock` | boolean |
| `stockStatus` | string |
| `brand` | string |
| `brandCode` | string |
| `categories` | list |
| `categoryPath` | string |
| `imageUrl` | string |
| `imageUrls` | list |
| `ean` | string |
| `rating` | float |
| `reviewCount` | integer |
| `maxOrderQuantity` | integer |
| `purchasable` | boolean |
| `preOrder` | boolean |
| `isHalal` | boolean |
| `isOrganic` | boolean |
| `isCleanBeauty` | boolean |
| `isOutlet` | boolean |
| `isPrescription` | boolean |
| `isAdultOnly` | boolean |
| `isVirtualProduct` | boolean |
| `isPackItem` | boolean |
| `isRefillPack` | boolean |
| `isSubscribable` | boolean |
| `isPointRedemption` | boolean |
| `isStoreOnly` | boolean |
| `isSameDayDelivery` | boolean |
| `isStorePickupAllowed` | boolean |
| `isVirtualBundle` | boolean |
| `homeDeliveryOnly` | boolean |

---

[← All scrapers](../../README.md)
