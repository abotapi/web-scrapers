# PointHound Scraper

Scrape PointHound (pointhound.com) award flights and points deals by route or flexible dates. Extract points required, taxes, available seats, loyalty programs, transfer instructions and full flight segments. Supports flexible date searches and year-ahead deal discovery.

**[Open PointHound Scraper on Apify](https://apify.com/abotapi/pointhound-award-flight-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~pointhound-award-flight-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "origins": ["JFK"], "destinations": ["LHR"], "cabin": "economy", "sortBy": "points", "maxItems": 10, "maxPages": 1, "proxyConfiguration": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `origins` | array | Origins |
| `destinations` | array | Destinations |
| `departureDate` | string | Departure date |
| `dateBuffer` | boolean | Search /- 1 day around the date |
| `cabin` | string | Cabin |
| `passengers` | integer | Travelers |
| `sortBy` | string | Sort results by |
| `airlines` | array | Airline filter (route search) |
| `startDate` | string | Window start |
| `endDate` | string | Window end |
| `countries` | array | Destination-country filter (explore) |
| `earnPrograms` | array | Earn-program filter (explore) |
| `redeemPrograms` | array | Loyalty-program filter (explore) |
| `links` | array | Result-page links |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages (0  unlimited) |
| `proxyConfiguration` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip results delivered by earlier runs |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/pointhound-award-flight-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordId` | string |
| `kind` | string |
| `offerId` | string |
| `searchId` | string |
| `originCode` | string |
| `originName` | string |
| `destinationCode` | string |
| `destinationName` | string |
| `departureDate` | string |
| `cabin` | string |
| `passengers` | integer |
| `departsAt` | string |
| `arrivesAt` | string |
| `totalDurationMin` | integer |
| `totalStops` | integer |
| `flightNumbers` | string |
| `airlines` | string |
| `points` | integer |
| `bestPricePoints` | integer |
| `pointsPerPerson` | integer |
| `taxesUsd` | string |
| `taxesCurrency` | string |
| `sourceUpdatedAt` | string |
| `sourceCreatedAt` | string |
| `loyaltyProgram` | string |
| `programIdentifier` | string |
| `bookUrl` | string |
| `transferInstructions` | list |
| `segments` | list |
| `layovers` | list |
| `offerUrl` | string |
| `searchUrl` | string |
| `changeType` | string |
| `changedFields` | list |
| `firstSeenAt` | string |
| `lastSeenAt` | string |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
