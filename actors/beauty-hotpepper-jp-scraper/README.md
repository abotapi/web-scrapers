# Hot Pepper Beauty Scraper

Scrape Japanese hair, nail, relaxation and esthetic salons from Hot Pepper Beauty (beauty.hotpepper.jp). Search by area or keyword, or paste URLs. Returns address, phone, coordinates, rating, reviews count, hours, payment methods, features, coupons with prices and the latest review.

**[Open Hot Pepper Beauty Scraper on Apify](https://apify.com/abotapi/beauty-hotpepper-jp-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~beauty-hotpepper-jp-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "areas": ["新宿"], "serviceType": "hair", "maxReviewsPerSalon": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | What do you want to scrape |
| `areas` | array | Areas |
| `keywords` | array | Keywords |
| `serviceType` | string | Salon category |
| `subArea` | string | Sub-area |
| `minReviewCount` | integer | Minimum reviews |
| `minRating` | number | Minimum rating |
| `prefectures` | array | Prefectures |
| `urls` | array | Salon or list URLs |
| `fetchDetails` | boolean | Fetch salon detail pages |
| `includeReviews` | boolean | Add customer reviews to each salon |
| `maxReviewsPerSalon` | integer | Max reviews per salon |
| `maxPages` | integer | Max list pages per search |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/beauty-hotpepper-jp-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `salonId` | string |
| `name` | string |
| `displayName` | string |
| `salonName` | string |
| `schemaType` | string |
| `serviceType` | string |
| `url` | string |
| `sourceUrl` | string |
| `sourceListUrl` | string |
| `source` | string |
| `position` | integer |
| `catchphrase` | string |
| `description` | string |
| `image` | string |
| `thumbnails` | list |
| `labels` | list |
| `genreTags` | list |
| `features` | list |
| `rating` | float |
| `reviewCount` | integer |
| `blogCount` | integer |
| `couponCount` | integer |
| `coupons` | list |
| `latestReview` | object |
| `reviews` | null |
| `reviewsDelivered` | null |
| `genderPercentages` | object |
| `agePercentages` | object |
| `phone` | string |
| `address` | string |
| `prefecture` | string |
| `prefectureCode` | string |
| `regionCode` | string |
| `regionName` | string |
| `areaCode` | string |
| `areaName` | string |
| `subAreaCode` | null |
| `subAreaName` | null |
| `latitude` | float |
| `longitude` | float |

---

[← All scrapers](../../README.md)
