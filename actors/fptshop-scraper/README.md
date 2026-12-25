# FPT Shop Scraper

Scrape FPT Shop (fptshop.com.vn) phones, laptops, appliances and accessories by keyword, category or URL. Extract prices, original prices, discounts, instalment options, promotions, variants, stock availability, specifications, image galleries and ratings.

**[Open FPT Shop Scraper on Apify](https://apify.com/abotapi-labs/fptshop-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~fptshop-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["iphone"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "VN"}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search terms |
| `categories` | array | Categories or brands |
| `minPrice` | number | Minimum price (VND) |
| `maxPrice` | number | Maximum price (VND) |
| `sortBy` | string | Sort results by |
| `urls` | array | FPT Shop links |
| `fetchDetails` | boolean | Fetch full product details |
| `maxPages` | integer | Max pages per source |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Exclude already delivered rows |
| `changeScope` | string | Change scope (incremental mode only) |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Expire after missed scans (incremental |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `chatBotToken` | string | Chat bot token |
| `chatBotChatId` | string | Chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi-labs/fptshop-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `code` | string |
| `skuCode` | string |
| `name` | string |
| `displayName` | string |
| `slug` | string |
| `url` | string |
| `brand` | object |
| `industry` | object |
| `productType` | object |
| `group` | null |
| `categories` | null |
| `currency` | string |
| `price` | integer |
| `originalPrice` | integer |
| `currentPrice` | integer |
| `finalPrice` | null |
| `discount` | integer |
| `discountPercentage` | integer |
| `endTimeDiscount` | null |
| `installment` | object |
| `loyaltyPoint` | null |
| `promotions` | list |
| `specialPromotion` | null |
| `promotionDetails` | null |
| `keySellingPoints` | list |
| `units` | list |
| `totalInventory` | integer |
| `inventory` | null |
| `inStock` | null |
| `sold` | integer |
| `averageScore` | integer |
| `maxScore` | integer |
| `ratingCount` | null |
| `commentCount` | null |
| `ratingDistribution` | null |
| `image` | string |
| `primaryImage` | null |
| `images` | null |
| `unboxImages` | null |

---

[← All scrapers](../../README.md)
