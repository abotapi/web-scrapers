# Yahoo Taiwan Shopping Scraper

Scrape Yahoo奇摩購物 (Yahoo Taiwan Shopping) products across the shopping mall and marketplace. Extract prices, original prices, stock availability, image galleries, sellers, ratings and customer reviews. Supports keyword search, price filters, sorting and product or search URLs.

**[Open Yahoo Taiwan Shopping Scraper on Apify](https://apify.com/abotapi/yahoo-tw-shopping-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~yahoo-tw-shopping-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchKeywords": ["手機"], "sortBy": "relevance", "maxItems": 10, "maxReviews": 10, "proxyConfiguration": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchKeywords` | array | Search keywords |
| `priceMin` | integer | Price from (optional) |
| `priceMax` | integer | Price to (optional) |
| `sortBy` | string | Sort by |
| `listingUrls` | array | Links (search, product, store market) |
| `maxItems` | integer | Max items |
| `fetchDetails` | boolean | Fetch product details |
| `includeReviews` | boolean | Include reviews |
| `maxReviews` | integer | Max reviews per product |
| `proxyConfiguration` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/yahoo-tw-shopping-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `recordId` | string |
| `productId` | string |
| `name` | string |
| `url` | string |
| `market` | string |
| `query` | string |
| `price` | integer |
| `currency` | string |
| `listPrice` | integer |
| `minPrice` | null |
| `maxPrice` | null |
| `description` | string |
| `shortDescription` | null |
| `imageUrl` | string |
| `imageUrls` | list |
| `brand` | string |
| `brandId` | string |
| `seller` | null |
| `storeName` | null |
| `storeId` | null |
| `sellerUrl` | null |
| `sellerRatingUrl` | null |
| `sellerRatingPeople` | integer |
| `sellerRatingAvg` | integer |
| `categoryIds` | list |
| `categoryNames` | list |
| `taxonomyId` | string |
| `location` | null |
| `stockStatus` | string |
| `stockCount` | integer |
| `shelfStatus` | string |
| `inStock` | boolean |
| `buyCount` | integer |
| `likeCount` | null |
| `numBids` | null |
| `eventTags` | null |
| `options` | list |
| `payTypes` | list |
| `featureTitle` | string |

---

[← All scrapers](../../README.md)
