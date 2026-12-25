# CarSensor Japan Scraper

Scrape CarSensor (carsensor.net) used car listings across Japan by maker, model, prefecture, filters or URL. Extract prices, year, mileage, inspection, warranty, equipment, quality reports, photos and dealer details. Supports recurring price change monitoring.

**[Open CarSensor Japan Scraper on Apify](https://apify.com/abotapi/carsensor-net-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~carsensor-net-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "bodyType": "any", "sortBy": "default", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `keywords` | string | Keywords |
| `maker` | string | Maker |
| `model` | string | Model code |
| `prefecture` | string | Prefecture |
| `minPrice` | integer | Minimum total price (JPY) |
| `maxPrice` | integer | Maximum total price (JPY) |
| `minYear` | integer | Earliest model year |
| `maxYear` | integer | Latest model year |
| `maxMileageKm` | integer | Maximum mileage (km) |
| `bodyType` | string | Body type |
| `sortBy` | string | Sort order |
| `urls` | array | CarSensor links |
| `fetchDetails` | boolean | Read each car's own page |
| `maxPages` | integer | Max pages per source |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip cars delivered by earlier runs |
| `changeScope` | string | What counts as a change (recurring upd |
| `compactUpdates` | boolean | Short rows for updated cars (recurring |
| `expireAfterMissedScans` | integer | Missed scans before a car is marked go |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/carsensor-net-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `carId` | string |
| `detailUrl` | string |
| `maker` | string |
| `model` | string |
| `grade` | string |
| `fullTitle` | string |
| `catchCopy` | string |
| `bodyType` | string |
| `color` | string |
| `totalPriceManYen` | integer |
| `basePriceManYen` | float |
| `totalPriceJpy` | integer |
| `basePriceJpy` | integer |
| `extraCostsManYen` | float |
| `planPrices` | list |
| `year` | integer |
| `yearJp` | string |
| `mileageKm` | integer |
| `inspection` | string |
| `repairHistory` | string |
| `warranty` | string |
| `warrantyDetail` | string |
| `legalMaintenance` | string |
| `displacementCc` | integer |
| `transmission` | string |
| `drive` | string |
| `steering` | string |
| `seats` | integer |
| `doors` | integer |
| `fuel` | string |
| `engineType` | string |
| `chassisNoTail` | string |
| `recycleFee` | string |
| `oneOwner` | boolean |
| `nonSmoking` | boolean |
| `recordBook` | boolean |
| `newCar` | boolean |
| `unusedCar` | boolean |
| `ecoCar` | boolean |
| `equipment` | list |

---

[← All scrapers](../../README.md)
