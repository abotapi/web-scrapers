# Hemnet Sweden Scraper

Scrape Hemnet.se property listings and sold prices across Sweden. Search by county or municipality and extract homes for sale, historical sales, prices, locations and property details. Includes detail-page enrichment for comprehensive real estate research and market analysis.

**[Open Hemnet Sweden Scraper on Apify](https://apify.com/abotapi/jitty-uk-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~jitty-uk-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "surface": "both", "locations": ["Stockholms län", "Skåne län"], "maxItems": 10, "maxPages": 1, "proxyConfiguration": {"useApifyProxy": true, "apifyProxyGroups": ["UNBLOCKER"]}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `surface` | string | Surfaces |
| `locations` | array | Locations |
| `priceMin` | integer | Minimum asking price (SEK) |
| `priceMax` | integer | Maximum asking price (SEK) |
| `livingAreaMin` | integer | Minimum living area (m²) |
| `roomsMin` | integer | Minimum rooms |
| `housingForms` | array | Housing forms |
| `urls` | array | Links |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per scope |
| `fetchDetails` | boolean | Enrich each listing from its detail pa |
| `proxyConfiguration` | object | Proxy configuration |
| `expireAfterMissedScans` | integer | Expire after missed scans |
| `compactUpdates` | boolean | Compact update rows |
| `excludeAlreadyDelivered` | boolean | Exclude already-delivered rows |
| `changeScope` | string | Change scope |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Alert row limit |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/jitty-uk-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `recordId` | string |
| `listingId` | string |
| `url` | string |
| `title` | string |
| `streetAddress` | string |
| `packageType` | string |
| `projectId` | string |
| `location` | string |
| `housingForm` | string |
| `price` | integer |
| `priceFormatted` | string |
| `pricePerSqm` | integer |
| `rooms` | string |
| `livingArea` | integer |
| `livingAreaText` | string |
| `fee` | string |
| `publishedAt` | string |
| `labels` | list |
| `description` | string |
| `isHemnetBusiness` | boolean |
| `brokerName` | string |
| `brokerAgencyName` | string |
| `brokerAvatarUrl` | string |
| `brokerAgencyLogoUrl` | string |
| `imageUrl` | string |
| `imageUrls` | list |
| `detailFetched` | boolean |
| `latitude` | float |
| `longitude` | float |
| `postCode` | string |
| `roomsCount` | integer |
| `livingAreaFormatted` | string |
| `tenure` | string |
| `feeAmount` | integer |
| `runningCosts` | string |
| `constructionYear` | string |
| `energyClass` | string |
| `brf` | string |
| `daysOnHemnet` | integer |

---

[← All scrapers](../../README.md)
