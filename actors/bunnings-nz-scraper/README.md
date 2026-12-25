# Bunnings NZ Scraper

Scrape Bunnings New Zealand (bunnings.co.nz) products by keyword search. Extract product names, prices, descriptions, categories and customer reviews directly from store data. Returns one clean record per product, with prices included in search results for efficient product research.

**[Open Bunnings NZ Scraper on Apify](https://apify.com/abotapi-labs/bunnings-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~bunnings-nz-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "queries": ["drill"], "sortBy": "best-match", "maxItems": 10, "maxResults": 10, "maxPages": 1, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "NZ"}, "changeScope": "all", "maxReviewsPerProduct": 10}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `queries` | array | Search keywords |
| `sortBy` | string | Sort |
| `minPrice` | integer | Minimum price (NZD) |
| `maxPrice` | integer | Maximum price (NZD) |
| `urls` | array | Product links |
| `fetchDetails` | boolean | Fetch product details |
| `maxItems` | integer | Max items |
| `maxResults` | integer | Max results (alias) |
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
| `fetchReviews` | boolean | Fetch reviews |
| `maxReviewsPerProduct` | integer | Max reviews per product |

`*` required

Full details on the [scraper page](https://apify.com/abotapi-labs/bunnings-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `code` | string |
| `name` | string |
| `url` | string |
| `brand` | string |
| `brandUrl` | string |
| `brandIconUrl` | string |
| `colour` | null |
| `fsc` | boolean |
| `promotionalCampaign` | string |
| `promotionalCampaignStart` | string |
| `promotionalCampaignEnd` | string |
| `productOffers` | null |
| `currency` | string |
| `price` | integer |
| `rating` | float |
| `ratingCount` | integer |
| `badges` | null |
| `keySellingPoints` | list |
| `categoryPath` | list |
| `productRanges` | list |
| `unitOfPrice` | string |
| `variantCount` | integer |
| `colourCount` | integer |
| `sizeCount` | integer |
| `forHire` | boolean |
| `isTradeOnly` | boolean |
| `transactable` | boolean |
| `stockStatus` | string |
| `description` | string |
| `imageUrl` | string |
| `images` | list |
| `keyword` | string |
| `position` | integer |
| `searchTotal` | integer |
| `sourceUrl` | null |
| `scrapedAt` | string |
| `detailFetched` | boolean |
| `reviews` | null |
| `reviewsTotal` | null |

---

[← All scrapers](../../README.md)
