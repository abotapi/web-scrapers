# JobStreet Company Scraper

Scrape JobStreet company profiles and employee reviews across Malaysia, Singapore, Indonesia and the Philippines. Search by company, industry or URL. Extract company details, employee ratings, reviews and optional job listings. Supports nested reviews or flat datasets.

**[Open JobStreet Company Scraper on Apify](https://apify.com/abotapi/jobstreet-companies-reviews-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~jobstreet-companies-reviews-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "companies", "keywords": "maybank", "industry": "Information & Communication Technology", "country": "MY", "maxReviewsPerCompany": 10, "reviewSort": "helpful", "maxItems": 10, "proxyConfiguration": {"useApifyProxy": true, "apifyProxyGroups": []}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `urls` | array | Company URLs |
| `keywords` | string | Keywords |
| `industry` | string | Industry |
| `country` | string | Country |
| `maxReviewsPerCompany` | integer | Max reviews per company |
| `reviewSort` | string | Review sort order |
| `includeAISummary` | boolean | Include AI review summary |
| `includeJobs` | boolean | Include open jobs |
| `maxJobsPerCompany` | integer | Max jobs per company |
| `maxItems` | integer | Max items to return |
| `maxTimeSec` | integer | Max run time (seconds) |
| `proxyConfiguration` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/jobstreet-companies-reviews-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `slug` | string |
| `url` | string |
| `region` | string |
| `name` | string |
| `isClaimed` | boolean |
| `logoUrl` | string |
| `coverImageUrl` | string |
| `industry` | string |
| `totalJobs` | integer |
| `overviewText` | string |
| `companySize` | string |
| `perks` | list |
| `customStatement` | object |
| `ratingOverall` | integer |
| `reviewCount` | integer |
| `salaryRating` | integer |
| `recommendedPercent` | integer |
| `ratingBreakdown` | object |
| `categoryRatings` | list |
| `topReviews` | list |
| `topReviewCount` | integer |
| `scrapedAt` | string |
| `aiSummary` | object |
| `recordType` | string |

---

[← All scrapers](../../README.md)
