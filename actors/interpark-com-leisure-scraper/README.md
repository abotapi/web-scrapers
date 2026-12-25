# Interpark NOL Scraper

Scrape Interpark NOL leisure activities, including theme parks, water parks, spas, ski resorts, aquariums, zoos and classes. Extract product names, ticket prices, discounts, ratings, option-level prices, availability, full product details and customer reviews.

**[Open Interpark NOL Scraper on Apify](https://apify.com/abotapi/interpark-com-leisure-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~interpark-com-leisure-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "categories": ["10120011"], "sortBy": "relevance", "maxReviews": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `categories` | array | Categories |
| `sortBy` | string | Sort category results by |
| `minPrice` | integer | Minimum price (KRW) |
| `maxPrice` | integer | Maximum price (KRW) |
| `availableOnly` | boolean | Only purchasable products |
| `minRating` | number | Minimum rating (post-filter) |
| `urls` | array | Links |
| `fetchDetails` | boolean | Read each product's page |
| `fetchReviews` | boolean | Collect reviews |
| `maxReviews` | integer | Max reviews per product |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per category (does not cap o |
| `proxy` | object | Proxy configuration |
| `changeScope` | string | What counts as a change |
| `compactUpdates` | boolean | Compact change rows |
| `expireAfterMissedScans` | integer | Mark missing products as expired after |
| `notifyOnlyChanges` | boolean | Notify about changes only |
| `notificationLimit` | integer | Max products per notification |
| `slackWebhookUrl` | string | Slack webhook URL |
| `discordWebhookUrl` | string | Discord webhook URL |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/interpark-com-leisure-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `recordType` | string |
| `id` | string |
| `productId` | string |
| `title` | string |
| `url` | string |
| `category` | string |
| `categoryId` | integer |
| `region` | string |
| `validityInfo` | string |
| `price` | integer |
| `salePrice` | integer |
| `originalPrice` | integer |
| `discountPercent` | integer |
| `currency` | string |
| `rating` | float |
| `reviewCount` | integer |
| `benefitBadges` | list |
| `thumbnailBadges` | list |
| `thumbnail` | string |
| `position` | integer |
| `status` | string |
| `statusLabel` | string |
| `productType` | string |
| `productTypeLabel` | string |
| `briefIntroduction` | null |
| `notice` | null |
| `memberOnly` | boolean |
| `priceVariantName` | string |
| `discountAmount` | integer |
| `coupon` | null |
| `images` | list |
| `rollingImages` | list |
| `detailImages` | list |
| `imageCount` | integer |
| `videoUrl` | null |
| `usageInfo` | string |
| `refundInfo` | string |
| `serviceCenterInfo` | string |
| `summary` | string |

---

[← All scrapers](../../README.md)
