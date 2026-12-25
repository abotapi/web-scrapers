# Lotte ON Scraper

Scrape Lotte ON (lotteon.com), Lotte Group's Korean marketplace: product listings with prices, discounts, exact stock counts, seller details, other sellers and customer reviews. Search by keyword or paste product links.

**[Open Lotte ON Scraper on Apify](https://apify.com/abotapi/lotteon-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~lotteon-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "keywords": ["나이키"], "sortBy": "best-match", "maxReviews": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `keywords` | array | Search keywords |
| `sortBy` | string | Sort results by |
| `brands` | array | Brand filter |
| `stores` | array | Store filter |
| `delivery` | array | Delivery filter |
| `benefits` | array | Benefit filter |
| `promotions` | array | Promotions filter |
| `minPrice` | integer | Minimum price (KRW) |
| `maxPrice` | integer | Maximum price (KRW) |
| `urls` | array | Product or search links |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch customer reviews |
| `maxReviews` | integer | Max reviews per product |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per search |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `proxy` | object | Proxy configuration |
| `changeScope` | string | Change scope |
| `compactUpdates` | boolean | Compact updated rows |
| `expireAfterMissedScans` | integer | Scans before a product is expired |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/lotteon-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `recordType` | string |
| `id` | string |
| `productId` | string |
| `spdId` | string |
| `sitmId` | string |
| `name` | string |
| `url` | string |
| `brandId` | string |
| `brand` | string |
| `price` | integer |
| `originalPrice` | integer |
| `discountPercent` | integer |
| `currency` | string |
| `soldOut` | boolean |
| `stockQty` | integer |
| `reviewScore` | integer |
| `reviewsCount` | integer |
| `sellerName` | string |
| `sellerNo` | string |
| `categoryName` | string |
| `categoryId` | string |
| `promotions` | list |
| `flags` | list |
| `salesFlags` | list |
| `isAd` | boolean |
| `officialBrandStore` | boolean |
| `deliveryFee` | integer |
| `storeCode` | string |
| `imageUrl` | string |
| `deliveryToday` | boolean |
| `deliveryTomorrow` | boolean |
| `specifications` | list |
| `rank` | integer |
| `position` | integer |
| `keyword` | string |
| `searchTotal` | integer |
| `sourceUrl` | null |
| `ageLimitCode` | string |
| `isOversea` | boolean |

---

[← All scrapers](../../README.md)
