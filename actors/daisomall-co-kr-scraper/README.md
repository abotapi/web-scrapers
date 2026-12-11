# Daiso Korea Scraper

Scrape Daiso Korea (daisomall.co.kr) products by keyword, category, sales ranking or URL. Extract product names, prices, online stock availability, units sold, ratings and customer reviews. Supports category browsing and sales rankings by period for product and market research.

**[Open Daiso Korea Scraper on Apify](https://apify.com/abotapi/daisomall-co-kr-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~daisomall-co-kr-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["수세미"], "sortBy": "recommendation", "rankingPeriod": "R", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `sortBy` | string | Sort by |
| `onlyNew` | boolean | Only NEW products |
| `rankingPeriod` | string | Ranking period |
| `rankingCategories` | array | Ranking category codes |
| `urls` | array | Links to read |
| `excludeSoldOut` | boolean | Exclude sold-out products |
| `excludeBoxProducts` | boolean | Exclude box listings |
| `fetchDetails` | boolean | Fetch product details and reviews |
| `maxReviews` | integer | Reviews per product |
| `minPrice` | integer | Minimum price (KRW) |
| `maxPrice` | integer | Maximum price (KRW) |
| `minRating` | number | Minimum rating |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerScope` | integer | Max items per keyword or link |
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

Full details on the [scraper page](https://apify.com/abotapi/daisomall-co-kr-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `id` | string |
| `productId` | string |
| `title` | string |
| `name` | string |
| `brand` | null |
| `brandCode` | null |
| `price` | integer |
| `currency` | string |
| `inStock` | boolean |
| `stockOnline` | integer |
| `soldOut` | boolean |
| `isNew` | boolean |
| `onlineOnly` | boolean |
| `isOptionProduct` | boolean |
| `rating` | float |
| `reviewsCount` | integer |
| `totalOrders` | integer |
| `interest` | integer |
| `imageUrl` | string |
| `images` | list |
| `imageCount` | integer |
| `categoryLarge` | string |
| `categoryMiddle` | string |
| `categorySmall` | string |
| `categoryLargeCode` | string |
| `categoryMiddleCode` | string |
| `categorySmallCode` | string |
| `category` | string |
| `categoryPath` | list |
| `categoryCodes` | list |
| `saleStatus` | string |
| `buyAgeLimit` | string |
| `watchingText` | string |
| `saleStartAt` | null |
| `boxProductNo` | string |
| `courierDelivery` | boolean |
| `storePickup` | boolean |
| `sameDayDelivery` | null |
| `bulkOrder` | boolean |

---

[← All scrapers](../../README.md)
