# PAP.fr Scraper

Scrape PAP.fr real estate listings across France. Extract property prices, addresses, room counts, floor areas, full photo galleries, descriptions and location details including arrondissement, department and region. Ideal for property research, price comparison and market analysis.

**[Open PAP.fr Scraper on Apify](https://apify.com/abotapi/pap-fr-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~pap-fr-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "filter", "locations": [{"city": "Paris"}], "listingType": "Buy", "propertyType": "Apartment", "sortBy": "Default", "maxPages": 1, "maxListings": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "IT"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | 1. Search mode |
| `locations` | array | Locations to search (Filter mode) |
| `listingType` | string | Buy or rent (Filter mode) |
| `listingTypes` | array | Buy and rent in one run (Filter mode) |
| `propertyType` | string | Property type (Filter mode) |
| `roomsMin` | integer | Min rooms / pièces (Filter mode) |
| `roomsMax` | integer | Max rooms / pièces (Filter mode) |
| `bedroomsMin` | integer | Min bedrooms / chambres (Filter mode) |
| `bedroomsMax` | integer | Max bedrooms / chambres (Filter mode) |
| `priceMin` | integer | Min price  (Filter mode) |
| `priceMax` | integer | Max price  (Filter mode) |
| `surfaceMin` | integer | Min living area m² (Filter mode) |
| `surfaceMax` | integer | Max living area m² (Filter mode) |
| `landSurfaceMin` | integer | Min land area m² (Filter mode) |
| `landSurfaceMax` | integer | Max land area m² (Filter mode) |
| `propertyTypes` | array | Property types  several at once (Filte |
| `features` | array | Features (Filter mode) |
| `excludeNewBuild` | boolean | Exclude new-build programmes (Filter m |
| `strictLocation` | boolean | Exact location only (Filter mode) |
| `sortBy` | string | Sort order (Filter mode) |
| `urls` | array | Search URLs (URL mode) |
| `references` | array | Listing references (both modes) |
| `maxPages` | integer | Max pages per search |
| `maxListings` | integer | Max total listings |
| `fetchDetails` | boolean | Visit each listing's detail page |
| `proxy` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/pap-fr-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `url` | string |
| `listingType` | string |
| `propertyType` | string |
| `title` | string |
| `priceValue` | integer |
| `priceCurrency` | string |
| `priceDisplay` | string |
| `rooms` | integer |
| `livingSpace` | integer |
| `bedrooms` | integer |
| `floor` | integer |
| `hoaChargesYearly` | null |
| `propertyTaxYearly` | null |
| `heatingType` | string |
| `description` | string |
| `streetAddress` | string |
| `city` | string |
| `postcode` | string |
| `arrondissement` | string |
| `department` | string |
| `region` | string |
| `departmentCode` | string |
| `latitude` | float |
| `longitude` | float |
| `energyClass` | string |
| `ghgClass` | null |
| `isActive` | boolean |
| `reference` | string |
| `sellerPhone` | string |
| `seller` | object |
| `refusesCommercialSolicitation` | boolean |
| `propertyCategory` | string |
| `badge` | string |
| `isExclusive` | boolean |
| `isFeatured` | boolean |
| `hasVirtualTour` | boolean |
| `virtualTourUrl` | string |
| `phones` | list |
| `hasEmail` | boolean |

---

[← All scrapers](../../README.md)
