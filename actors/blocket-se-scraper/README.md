# Blocket Sweden Scraper

Scrape Blocket, Sweden's largest marketplace: used cars, motorcycles, boats and goods with prices, specs, equipment, location, photos and seller type. Search by keyword and filters or paste links, and monitor price changes with recurring updates.

**[Open Blocket Sweden Scraper on Apify](https://apify.com/abotapi/blocket-se-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~blocket-se-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "segment": "car", "fuel": "any", "bodyType": "any", "transmission": "any", "sellerType": "any", "condition": "any", "tradeType": "any", "sortBy": "default", "maxPages": 1, "maxItems": 10, "maxResults": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `segment` | string | What to search |
| `keywords` | string | Keywords |
| `searchQuery` | string | Search query |
| `make` | string | Make |
| `model` | string | Model (cars) |
| `category` | string | Category (goods) |
| `region` | string | Region or town |
| `location` | string | Region (pick from the list) |
| `minPrice` | integer | Minimum price (SEK) |
| `maxPrice` | integer | Maximum price (SEK) |
| `minYear` | integer | Earliest model year |
| `maxYear` | integer | Latest model year |
| `maxMileage` | integer | Maximum mileage (Swedish mil) |
| `fuel` | string | Fuel (cars) |
| `bodyType` | string | Body type (cars) |
| `transmission` | string | Transmission (cars) |
| `sellerType` | string | Seller type |
| `condition` | string | Condition (goods) |
| `tradeType` | string | Ad type (goods) |
| `newToday` | boolean | Only ads published today |
| `sortBy` | string | Sort order |
| `urls` | array | Blocket links |
| `fetchDetails` | boolean | Read each ad's own page |
| `maxPages` | integer | Max pages per source |
| `maxItems` | integer | Max items |
| `maxResults` | integer | Max results |
| `proxy` | object | Proxy configuration |
| `proxyConfiguration` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip ads delivered by earlier runs |
| `changeScope` | string | What counts as a change (recurring upd |
| `compactUpdates` | boolean | Short rows for updated ads (recurring  |
| `expireAfterMissedScans` | integer | Missed scans before an ad is marked go |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/blocket-se-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `ad_id` | integer |
| `url` | string |
| `segment` | string |
| `title` | string |
| `description` | string |
| `price` | integer |
| `priceExVat` | null |
| `rightToExchange` | null |
| `currency` | string |
| `year` | integer |
| `mileage` | integer |
| `mileageUnit` | string |
| `mileageKm` | integer |
| `make` | string |
| `series` | string |
| `model` | string |
| `modelSpecification` | string |
| `bodyType` | string |
| `fuel` | string |
| `transmission` | string |
| `enginePowerHp` | integer |
| `engineVolume` | integer |
| `wheelDrive` | string |
| `doors` | integer |
| `seats` | integer |
| `color` | string |
| `weight` | integer |
| `maxTrailerWeight` | integer |
| `bootLitres` | integer |
| `co2` | integer |
| `fuelConsumption` | float |
| `regno` | string |
| `chassisNumber` | string |
| `registrationClass` | string |
| `registrationDate` | string |
| `inspectionLast` | string |
| `inspectionNext` | string |
| `previousOwners` | integer |
| `salesForm` | string |

---

[← All scrapers](../../README.md)
