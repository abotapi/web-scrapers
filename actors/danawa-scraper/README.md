# Danawa Scraper

Scrape Danawa (danawa.com), Korea's price comparison platform, by keyword, category or product URL. Extract the lowest prices, individual shop offers, product variants, specifications, ratings and review counts. Ideal for price comparison, competitor analysis and market research.

**[Open Danawa Scraper on Apify](https://apify.com/abotapi/danawa-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~danawa-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["노트북"], "sortBy": "recommend", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | What do you want to scrape |
| `searchTerms` | array | Search keywords |
| `sortBy` | string | Sort by |
| `comparisonOnly` | boolean | Price comparison products only |
| `minPrice` | integer | Minimum price (KRW) |
| `maxPrice` | integer | Maximum price (KRW) |
| `urls` | array | Danawa links |
| `fetchDetails` | boolean | Add product details |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
| `baselineDatasetId` | string | Start from an existing dataset (increm |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact update rows (incremental mode  |
| `expireAfterMissedScans` | integer | Expire after N missed full scans (incr |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/danawa-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `productCode` | string |
| `productName` | string |
| `modelName` | string |
| `brandName` | string |
| `makerName` | string |
| `makerCode` | integer |
| `makerWebsite` | string |
| `categorySeq1` | integer |
| `categorySeq2` | integer |
| `categorySeq3` | integer |
| `categorySeq4` | integer |
| `categoryNameList` | list |
| `uiCategoryNavigation` | string |
| `minPrice` | integer |
| `averagePrice` | integer |
| `memberPrice` | integer |
| `totalPrice` | integer |
| `postPrice` | integer |
| `initialPrice` | integer |
| `priceTypeName` | string |
| `shopCount` | integer |
| `priceCompareStatusType` | string |
| `wishlistCount` | integer |
| `reviewCount` | integer |
| `commentCount` | integer |
| `rating` | float |
| `makeDate` | string |
| `inputDate` | string |
| `priceModifyDate` | string |
| `imageUrl` | string |
| `images` | list |
| `linkUrl` | string |
| `url` | string |
| `bundleList` | list |
| `specs` | list |
| `videoId` | string |
| `kcCertificationCode` | string |
| `offerCount` | integer |
| `lowPrice` | integer |

---

[← All scrapers](../../README.md)
