# Briscoes NZ Scraper

Scrape Briscoes New Zealand (briscoes.co.nz) homeware, kitchen, appliances, bedroom and furniture products. Extract product names, prices, discounts, stock availability and customer reviews. Search by keyword or paste product, category and search URLs.

**[Open Briscoes NZ Scraper on Apify](https://apify.com/abotapi-labs/briscoes-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~briscoes-nz-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "queries": ["pan"], "sortBy": "best-match", "maxReviewsPerProduct": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `queries` | array | Search keywords |
| `sortBy` | string | Sort results by |
| `categories` | array | Category URL paths |
| `minPrice` | integer | Minimum price (KRW) |
| `maxPrice` | integer | Maximum price (KRW) |
| `urls` | array | Product or search links |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch customer reviews |
| `maxReviewsPerProduct` | integer | Max reviews per product |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per search |
| `proxy` | object | Proxy configuration |
| `changeScope` | string | Change scope |
| `compactUpdates` | boolean | Compact updated rows |
| `expireAfterMissedScans` | integer | Scans before a product is expired |
| `excludeAlreadyDelivered` | boolean | Skip already-delivered products |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi-labs/briscoes-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `code` | string |
| `name` | string |
| `url` | string |
| `canonicalUrl` | string |
| `sku` | string |
| `status` | string |
| `stockStatus` | string |
| `currency` | string |
| `price` | integer |
| `specialPrice` | null |
| `discountPercent` | null |
| `description` | null |
| `metaTitle` | null |
| `metaDescription` | null |
| `imageUrl` | string |
| `images` | list |
| `categories` | list |
| `categoryCode` | string |
| `rating` | null |
| `averageRating` | integer |
| `reviewCount` | integer |
| `variantCount` | integer |
| `variants` | list |
| `keyword` | string |
| `position` | integer |
| `searchTotal` | integer |
| `sourceUrl` | null |
| `scrapedAt` | string |
| `detailFetched` | boolean |
| `reviews` | list |
| `reviewsCollected` | integer |
| `reviewsTotal` | integer |
| `reviewsFetched` | boolean |
| `changeType` | null |
| `changedFields` | null |
| `firstSeenAt` | null |
| `lastChangedAt` | null |
| `listedAt` | null |

---

[← All scrapers](../../README.md)
