# Pisos.com Scraper

Scrape Pisos.com property listings for sale and rent across Spain by location or URL. Extract prices, price drops, floor areas, rooms, features, photo galleries, GPS coordinates, energy ratings and agency contacts. Supports search results, agency pages and property links.

**[Open Pisos.com Scraper on Apify](https://apify.com/abotapi/pisos-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~pisos-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "locations": ["Madrid Capital"], "operation": "sale", "propertyType": "homes", "advertiserType": "all", "maxPages": 1, "maxItems": 10, "maxListings": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | What do you want to scrape |
| `locations` | array | Places |
| `operation` | string | Operation |
| `propertyType` | string | Property type |
| `minPrice` | integer | Minimum price (EUR) |
| `maxPrice` | integer | Maximum price (EUR) |
| `minRooms` | integer | Minimum bedrooms |
| `minBathrooms` | integer | Minimum bathrooms |
| `minArea` | integer | Minimum area (m2) |
| `maxArea` | integer | Maximum area (m2) |
| `maxRooms` | integer | Maximum bedrooms |
| `advertiserType` | string | Advertiser type |
| `keyword` | string | Keyword |
| `location` | string | Single location (alias) |
| `transactionType` | string | Transaction type (alias) |
| `urls` | array | pisos.com links |
| `fetchDetails` | boolean | Add property details |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `maxListings` | integer | Maximum listings (alias) |
| `proxy` | object | Proxy |
| `proxyConfiguration` | object | Proxy configuration (alias) |
| `excludeAlreadyDelivered` | boolean | Skip properties delivered by earlier r |
| `baselineDatasetId` | string | Start from an existing dataset (increm |
| `changeScope` | string | What counts as a change (incremental m |
| `expireAfterMissedScans` | integer | Expire after N missed full scans (incr |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/pisos-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `id` | string |
| `nonEncryptedId` | string |
| `referenceId` | string |
| `state` | string |
| `url` | string |
| `externalUrl` | null |
| `title` | string |
| `subtitle` | string |
| `description` | string |
| `zoneName` | string |
| `orderDate` | string |
| `updatedDate` | string |
| `fromDate` | null |
| `isNew` | boolean |
| `operationType` | string |
| `price` | integer |
| `previousPrice` | null |
| `currency` | string |
| `temporaryRental` | boolean |
| `vacationRental` | boolean |
| `rentToOwn` | boolean |
| `propertyTypeId` | string |
| `propertyFamily` | string |
| `propertySubfamily` | string |
| `propertyType` | string |
| `propertySubtype` | null |
| `areaUsable` | integer |
| `areaBuilt` | integer |
| `rooms` | integer |
| `bathrooms` | integer |
| `floor` | string |
| `age` | string |
| `communityFees` | string |
| `conservationState` | string |
| `exterior` | boolean |
| `orientation` | string |
| `terrace` | null |
| `sunny` | null |
| `energyCertificateState` | string |

---

[← All scrapers](../../README.md)
