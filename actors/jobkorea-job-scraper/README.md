# JobKorea Scraper

Scrape JobKorea (jobkorea.co.kr) job listings by keyword, region, career level or employment type. Extract job titles, salaries, deadlines, requirements, benefits, workplace locations, HR contacts, full descriptions and company profiles.

**[Open JobKorea Scraper on Apify](https://apify.com/abotapi/jobkorea-job-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~jobkorea-job-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["python"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "maxResults": 10, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `searchQueries` | array | Search keywords (alias) |
| `locations` | array | Regions |
| `careerType` | string | Career level |
| `employmentTypes` | array | Employment types |
| `sortBy` | string | Sort by |
| `urls` | array | Links |
| `startUrls` | array | Links (alias) |
| `fetchDetails` | boolean | Fetch posting details |
| `includeJobDetails` | boolean | Fetch posting details (alias) |
| `includeCompanyDetails` | boolean | Include company details |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `maxResults` | integer | Max items (alias) |
| `maxResultsPerQuery` | integer | Max items per keyword |
| `proxy` | object | Proxy |
| `excludeAlreadyDelivered` | boolean | Skip postings delivered by earlier run |
| `expireAfterMissedScans` | integer | Expire after missed scans (incremental |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/jobkorea-job-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `legacyJobNo` | string |
| `jobHubId` | string |
| `url` | string |
| `title` | string |
| `statusType` | string |
| `postingType` | string |
| `createdAt` | string |
| `firstPostedAt` | string |
| `updatedAt` | string |
| `applicationStartAt` | string |
| `applicationEndAt` | string |
| `alwaysHire` | boolean |
| `closeOnHire` | boolean |
| `vacancy` | string |
| `workFields` | list |
| `jobClassificationCodes` | list |
| `industryCodes` | list |
| `keywords` | null |
| `employmentType` | string |
| `careers` | list |
| `careerType` | string |
| `educationCode` | string |
| `graduationType` | string |
| `gender` | string |
| `ageRange` | null |
| `languages` | null |
| `preferences` | null |
| `payType` | string |
| `payRange` | null |
| `payOptionTypes` | null |
| `benefits` | null |
| `workplaceAddress` | string |
| `latitude` | float |
| `longitude` | float |
| `nearbySubway` | null |
| `workSchedule` | object |
| `applyChannels` | list |
| `hrContactName` | null |
| `hrContactDepartment` | null |

---

[← All scrapers](../../README.md)
