# SSG.com Scraper

Scrape SSG.com (Shinsegae Group) products by keyword or URL. Extract KRW prices, discounts, stock levels, brands, mall names, delivery details and customer reviews. Supports search filters, sorting, product and search URLs, and automatic pagination.

**[Open SSG.com Scraper on Apify](https://apify.com/abotapi/ssg-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~ssg-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "query": "노트북", "mall": "all", "sort": "best", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `query` | string | Search keyword |
| `mall` | string | Mall |
| `sort` | string | Sort |
| `minPrice` | integer | Min price (KRW) |
| `maxPrice` | integer | Max price (KRW) |
| `brand` | string | Brand filter |
| `freeShippingOnly` | boolean | Free shipping only |
| `excludeUsed` | boolean | Exclude used products |
| `excludeAds` | boolean | Exclude sponsored listings |
| `urls` | array | Links |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch customer reviews |
| `maxReviews` | integer | Reviews per product |
| `maxPages` | integer | Pages per search |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/ssg-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `itemId` | string |
| `itemName` | string |
| `brandName` | string |
| `brandEngNm` | null |
| `mallName` | string |
| `siteNo` | string |
| `salestrNo` | string |
| `url` | string |
| `imageUrl` | string |
| `imageUrls` | list |
| `price` | integer |
| `originalPrice` | integer |
| `discountPercent` | null |
| `currency` | string |
| `reviewCount` | null |
| `stockQty` | integer |
| `isSoldOut` | boolean |
| `stockStatusText` | null |
| `deliveryFee` | integer |
| `deliveryText` | string |
| `deliveryEtaText` | null |
| `isAd` | boolean |
| `isFreebie` | boolean |
| `hashTags` | list |
| `shppTypeCode` | string |
| `rankIndex` | integer |
| `modelInfo` | string |
| `advertisingBadge` | null |
| `reviews` | list |
| `detailFetched` | boolean |
| `reviewsFetched` | boolean |
| `changeType` | string |
| `changedFields` | list |
| `firstSeenAt` | null |
| `lastSeenAt` | null |

---

[← All scrapers](../../README.md)
