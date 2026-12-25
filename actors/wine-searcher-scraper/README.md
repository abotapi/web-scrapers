# Wine-Searcher Scraper

Look up wines on wine-searcher.com by name, URL, or LWIN code. Returns 30+ fields, including critic scores, prices, grape, region, appellation, producer, label image, user ratings, food pairing, live offer counts, cheapest merchant offer, and optional critic review breakdown.

**[Open Wine-Searcher Scraper on Apify](https://apify.com/abotapi/wine-searcher-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~wine-searcher-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"wineNames": ["Domaine Leflaive Puligny-Montrachet Les Pucelles 2020", "Petrus"], "urls": ["https://www.wine-searcher.com/find/petrus/2015", "https://www.wine-searcher.com/find/lwin11316442021"], "lwins": ["11316442021", "11084042019", "1131644"], "inputType": "auto", "maxItems": 10, "targetCurrency": "USD", "maxReviewsPerWine": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "FR"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `wineNames` | array | Wine names |
| `urls` | array | Wine-Searcher links (optional) |
| `lwins` | array | LWIN codes (optional) |
| `inputType` * | string | Input type (leave on Auto-detect) |
| `vintageFrom` | integer | Vintage from (first year) |
| `vintageTo` | integer | Vintage to (last year) |
| `maxItems` | integer | Max wines (each wine-year counts as 1) |
| `fetchOffers` | boolean | Fetch merchant offers |
| `targetCurrency` | string | Display currency for converted prices |
| `fetchReviews` | boolean | Fetch critic reviews |
| `maxReviewsPerWine` | integer | Max reviews per wine |
| `onlyWithRatings` | boolean | Only wines with critic ratings |
| `sessionCookie` | string | Your session cookie (optional) |
| `jsDirectMode` | boolean | Walk the James Suckling index |
| `jsSessionCookie` | string | JamesSuckling.com session cookie (opti |
| `jsKeywords` | array | James Suckling keywords |
| `jsCountry` | string | James Suckling country filter |
| `jsVintageFrom` | integer | James Suckling vintage from |
| `jsVintageTo` | integer | James Suckling vintage to |
| `jsMaxNotes` | integer | Max James Suckling notes |
| `concurrency` | integer | Parallel lookups (no longer used) |
| `proxy` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/wine-searcher-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `status` | string |
| `inputValue` | string |
| `inputType` | string |
| `wineSearcherUrl` | string |
| `wineName` | string |
| `vintage` | integer |
| `appellation` | string |
| `region` | string |
| `origin` | string |
| `grapeVariety` | string |
| `producer` | string |
| `beverageType` | string |
| `style` | string |
| `description` | string |
| `labelImageUrl` | string |
| `score` | integer |
| `scoreBestRating` | integer |
| `criticReviewsCount` | integer |
| `criticReviews` | list |
| `criticScores` | object |
| `criticNotes` | null |
| `avgPrice` | integer |
| `avgPriceCurrency` | string |
| `cheapestPriceAmount` | null |
| `cheapestPriceCurrency` | null |
| `cheapestPriceMerchant` | null |
| `cheapestPriceEur` | null |
| `cheapestPriceConverted` | null |
| `targetCurrency` | string |
| `cheapestPriceMerchantUrl` | null |
| `bottlesPerUnit` | null |
| `offers` | list |
| `offersPages` | null |
| `offersCount` | integer |
| `highestPriceAmount` | null |
| `highestPriceCurrency` | null |
| `medianPriceAmount` | null |
| `merchantCount` | null |
| `wineryName` | string |
| `searchLocation` | string |

---

[← All scrapers](../../README.md)
