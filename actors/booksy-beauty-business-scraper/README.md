# Booksy Scraper

Scrape Booksy beauty businesses across the US, UK and Poland by category, location or URL. Extract business profiles, service menus, prices, durations, photos, opening hours, ratings and client reviews. Supports resume, incremental updates and MCP export.

**[Open Booksy Scraper on Apify](https://apify.com/abotapi/booksy-beauty-business-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~booksy-beauty-business-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "locations": ["Orlando"], "market": "us", "category": "barber", "sortOrder": "score", "maxReviews": 10, "maxItems": 10, "maxPages": 1, "proxyConfiguration": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `locations` | array | Locations |
| `market` | string | Market |
| `category` | string | Category |
| `searchQuery` | string | Keyword (optional) |
| `sortOrder` | string | Sort results by |
| `minRating` | number | Min rating |
| `onlineOnly` | boolean | Online booking only |
| `travelingOnly` | boolean | Mobile / traveling businesses only |
| `urls` | array | Links |
| `fetchDetails` | boolean | Fetch business profiles |
| `fetchReviews` | boolean | Fetch client reviews |
| `maxReviews` | integer | Max reviews per business |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per location |
| `proxyConfiguration` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/booksy-beauty-business-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordId` | string |
| `kind` | string |
| `businessId` | integer |
| `name` | string |
| `slug` | string |
| `url` | string |
| `bookingUrl` | string |
| `subdomain` | string |
| `market` | string |
| `currency` | string |
| `primaryCategoryId` | integer |
| `primaryCategoryName` | string |
| `address` | string |
| `city` | string |
| `state` | string |
| `county` | string |
| `metro` | string |
| `zipCode` | string |
| `country` | string |
| `latitude` | float |
| `longitude` | float |
| `distanceKm` | integer |
| `rating` | float |
| `reviewsCount` | integer |
| `reviewsStars` | integer |
| `relevanceScore` | float |
| `serviceCount` | integer |
| `priceFrom` | integer |
| `priceTo` | integer |
| `services` | list |
| `imageUrl` | string |
| `imageCoverUrl` | string |
| `imageUrls` | list |
| `promoted` | boolean |
| `isRecommended` | boolean |
| `isRentingVenue` | boolean |
| `traveling` | boolean |
| `lowAvailability` | boolean |
| `maxDiscountRate` | integer |
| `bestOfBooksyBadge` | boolean |

---

[← All scrapers](../../README.md)
