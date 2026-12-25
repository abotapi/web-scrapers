# Hipcamp Scraper

Scrape Hipcamp campgrounds, RV parks, glamping and unique stays by US or AU region or listing link: price per night, rating, reviews, host, amenities, sites, photos, coordinates. Incremental monitoring, resume, MCP export.

**[Open Hipcamp Scraper on Apify](https://apify.com/abotapi/hipcamp-camping-glamping-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~hipcamp-camping-glamping-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "regions": ["california"], "category": "all", "maxItems": 10, "maxReviewsPerListing": 10, "proxyConfiguration": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `regions` | array | Regions |
| `category` | string | Category (search mode) |
| `listingInputs` | array | Listing links |
| `urls` | array | Listing links (alias) |
| `startUrls` | array | Start URLs (alias) |
| `maxItems` | integer | Max items |
| `maxReviewsPerListing` | integer | Max reviews per listing |
| `fetchDetails` | boolean | Read full detail for front-page listin |
| `proxyConfiguration` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/hipcamp-camping-glamping-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `recordId` | string |
| `listingId` | string |
| `maskedId` | string |
| `url` | string |
| `title` | string |
| `pricePerNight` | float |
| `totalPricePerNight` | float |
| `currency` | string |
| `recommendsPercentage` | integer |
| `recommendsCount` | integer |
| `bookingsCount` | integer |
| `favoritesCount` | integer |
| `campsitesCount` | integer |
| `landCategory` | string |
| `latitude` | float |
| `longitude` | float |
| `cityName` | string |
| `countyName` | string |
| `stateName` | string |
| `stateAbbrvName` | string |
| `countryCode` | string |
| `accommodationTypes` | list |
| `isStarHost` | boolean |
| `summary` | string |
| `tileSummary` | string |
| `imageUrl` | string |
| `photoFilenames` | list |
| `detailLoaded` | boolean |
| `raw` | object |

---

[← All scrapers](../../README.md)
