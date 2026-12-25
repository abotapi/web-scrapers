# Hot Pepper Gourmet Scraper

Scrape Hot Pepper Gourmet (hotpepper.jp) restaurants and bars across Japan by prefecture, area, genre or URL. Extract names, addresses, phone numbers, GPS, ratings, reviews, budgets, opening hours, seating, facilities, coupons and reservation links.

**[Open Hot Pepper Gourmet Scraper on Apify](https://apify.com/abotapi/hotpepper-jp-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~hotpepper-jp-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "locations": ["東京"], "sortBy": "default", "maxReviewsPerShop": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "maxResults": 10}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | What do you want to scrape |
| `locations` | array | Locations |
| `genres` | array | Genres |
| `netReservationOnly` | boolean | Online reservation only |
| `sortBy` | string | Order |
| `minRating` | number | Minimum rating |
| `minReviewCount` | integer | Minimum reviews |
| `urls` | array | Restaurant or list URLs |
| `fetchDetails` | boolean | Fetch restaurant detail pages |
| `includeReviews` | boolean | Add more customer reviews to each rest |
| `maxReviewsPerShop` | integer | Max reviews per restaurant |
| `maxPages` | integer | Max list pages per list |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy |
| `excludeAlreadyDelivered` | boolean | Skip restaurants delivered by earlier  |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |
| `prefecture` | string | Prefecture (alias) |
| `genre` | string | Genre (alias) |
| `subArea` | string | Sub-area (alias) |
| `startUrls` | array | Start URLs (alias) |
| `maxResults` | integer | Max results (alias) |
| `includeDetails` | boolean | Include details (alias) |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/hotpepper-jp-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `shopId` | string |
| `name` | string |
| `displayName` | string |
| `url` | string |
| `genre` | string |
| `genreCode` | string |
| `area` | string |
| `areaCode` | string |
| `subArea` | string |
| `subAreaCode` | string |
| `prefecture` | string |
| `city` | string |
| `nearestStation` | string |
| `tags` | list |
| `catchphrase` | string |
| `photo` | string |
| `badges` | list |
| `cardAccepted` | boolean |
| `smokingPolicy` | string |
| `dinnerBudget` | string |
| `lunchBudget` | null |
| `budgetDetail` | string |
| `access` | string |
| `accessFull` | string |
| `latitude` | float |
| `longitude` | float |
| `isPromoted` | boolean |
| `couponTitle` | string |
| `couponUrl` | string |
| `rating` | float |
| `reviewCount` | integer |
| `reviews` | list |
| `reviewsDelivered` | null |
| `address` | string |
| `phone` | string |
| `hours` | string |
| `closedDays` | string |
| `creditCards` | string |
| `eMoney` | string |
| `qrPayments` | string |

---

[← All scrapers](../../README.md)
