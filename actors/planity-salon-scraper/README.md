# Planity Scraper

Scrape Planity salons across France, Germany and Belgium by city, service or URL. Extract service menus, prices, durations, photos, opening hours, staff, ratings and client reviews. Supports salon and search URLs, resume, incremental updates and MCP export.

**[Open Planity Scraper on Apify](https://apify.com/abotapi/planity-salon-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~planity-salon-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "market": "fr", "cities": ["Paris"], "service": "Coiffeur", "sortBy": "relevance", "maxReviews": 10, "maxItems": 10, "maxPages": 1, "proxyConfiguration": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "FR"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `market` | string | Country |
| `cities` | array | Cities |
| `service` | string | Service (optional) |
| `searchQuery` | string | Keyword (optional) |
| `sortBy` | string | Sort results by |
| `minRating` | number | Min rating |
| `urls` | array | Links |
| `fetchDetails` | boolean | Fetch salon profiles |
| `fetchReviews` | boolean | Fetch client reviews |
| `maxReviews` | integer | Max reviews per salon |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per city |
| `proxyConfiguration` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/planity-salon-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordId` | string |
| `kind` | string |
| `salonId` | string |
| `slug` | string |
| `name` | string |
| `url` | string |
| `market` | string |
| `country` | string |
| `currency` | string |
| `categories` | list |
| `categoryTags` | list |
| `address` | string |
| `city` | string |
| `postalCode` | string |
| `latitude` | float |
| `longitude` | float |
| `phoneNumber` | string |
| `description` | string |
| `rating` | float |
| `ratingAverage` | float |
| `reviewsCount` | integer |
| `ratingGlobal` | integer |
| `openingHoursText` | string |
| `hasAvailabilities` | boolean |
| `acceptsGiftVoucher` | boolean |
| `hasPos` | boolean |
| `hasOnlinePurchasableServices` | boolean |
| `hideServicePrices` | boolean |
| `hideServiceDurations` | boolean |
| `mainType` | string |
| `types` | list |
| `statsAll` | integer |
| `statsWeb` | integer |
| `placeId` | string |
| `parentPlaceId` | string |
| `imageUrl` | string |
| `imageUrls` | list |
| `photosCount` | integer |
| `reviews` | list |
| `reviewsDelivered` | integer |

---

[← All scrapers](../../README.md)
