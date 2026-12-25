# Rakuten Japan & Taiwan Scraper

Search Rakuten Ichiba Japan and Rakuten Taiwan by keyword, category or URL. Collect prices in JPY or TWD, shop details, stock and customer reviews. Compare variants and shipping fees in Japan, follow daily and weekly bestsellers in Taiwan, and track changes on a schedule.

**[Open Rakuten Japan & Taiwan Scraper on Apify](https://apify.com/abotapi/rakuten-ichiba-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~rakuten-ichiba-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"country": "jp", "mode": "search", "urlSource": "editor", "queries": ["コーヒー"], "sortBy": "standard", "condition": "any", "maxItems": 10, "maxPages": 1, "maxReviewsPerItem": 10, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `country` | string | Country |
| `mode` * | string | How to find products |
| `urlSource` | string | URL source |
| `queries` | array | Japan keywords |
| `jpCategories` | array | Categories |
| `jpBrands` | array | Brands |
| `jpShops` | array | Shops |
| `shopUrlCodes` | array | Shop codes (keyword search by code) |
| `sortBy` | string | Sort results by |
| `minRating` | string | Minimum review rating |
| `condition` | string | Item condition |
| `japanUrls` | array | Japan URLs |
| `twQueries` | array | Taiwan keywords |
| `twCategories` | array | Categories |
| `twPeriods` | array | Ranking periods (without keywords) |
| `taiwanUrls` | array | Taiwan URLs |
| `maxItems` | integer | Max products (total) |
| `maxPages` | integer | Max result pages per search |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `fetchDetails` | boolean | Fetch product details |
| `shippingPrefecture` | string | Ship-to prefecture (Japan only) |
| `fetchReviews` | boolean | Fetch reviews |
| `maxReviewsPerItem` | integer | Max reviews per product |
| `twExcludeAlreadyDelivered` | boolean | Skip previously delivered Taiwan produ |
| `proxy` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/rakuten-ichiba-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `itemCode` | string |
| `itemUrl` | string |
| `url` | string |
| `variantId` | string |
| `name` | string |
| `subtitle` | null |
| `brand` | null |
| `productUrl` | null |
| `shopId` | string |
| `shopName` | string |
| `shopUrlCode` | string |
| `shopUrl` | string |
| `shopRating` | null |
| `shopReviewCount` | null |
| `shopIsExcellent` | boolean |
| `shopIs39` | boolean |
| `price` | integer |
| `currency` | string |
| `priceMin` | integer |
| `priceMax` | integer |
| `hasPriceRange` | boolean |
| `unitPriceDisplay` | string |
| `unitCount` | integer |
| `unitLabel` | string |
| `subscriptionPrice` | null |
| `originalPrice` | null |
| `originalPriceLabel` | null |
| `discountPercent` | null |
| `pointCount` | integer |
| `pointBaseMultiplier` | integer |
| `pointItemMultiplier` | null |
| `pointShopMultiplier` | null |
| `pointDealMultiplier` | null |
| `isSuperDeal` | boolean |
| `isSponsored` | boolean |
| `isSoldOut` | boolean |
| `availability` | string |
| `shippingFee` | integer |
| `isFreeShipping` | boolean |

---

[← All scrapers](../../README.md)
