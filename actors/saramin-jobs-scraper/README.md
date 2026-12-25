# Saramin Scraper

Scrape Saramin (saramin.co.kr) job listings by keyword, filters or URL. Extract job titles, companies, salaries, experience requirements, locations, GPS coordinates, benefits, full descriptions, application deadlines and company details.

**[Open Saramin Scraper on Apify](https://apify.com/abotapi/saramin-jobs-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~saramin-jobs-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["python"], "sortBy": "relation", "location": "any", "experience": "any", "education": "any", "maxPages": 1, "maxItems": 10, "maxResults": 10, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | What do you want to scrape |
| `searchTerms` | array | Search keywords |
| `query` | string | Keyword (single, alias of Search keywo |
| `sortBy` | string | Sort by |
| `location` | string | Work area |
| `locationNames` | array | Work areas by name |
| `experience` | string | Experience level |
| `education` | string | Education level |
| `jobTypes` | array | Employment types |
| `categoryCodes` | array | Job categories |
| `industryCodes` | array | Industries |
| `urls` | array | Saramin links |
| `fetchDetails` | boolean | Add job details |
| `fetchCompanyProfile` | boolean | Add company profile |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `maxResults` | integer | Max results (alias of Max items) |
| `proxy` | object | Proxy |
| `proxyConfiguration` | object | Proxy configuration (alias of Proxy) |
| `excludeAlreadyDelivered` | boolean | Skip jobs delivered by earlier runs |
| `baselineDatasetId` | string | Start from an existing dataset (increm |
| `expireAfterMissedScans` | integer | Expire after N missed full scans (incr |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/saramin-jobs-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `recIdx` | string |
| `title` | string |
| `jobUrl` | string |
| `applyUrl` | string |
| `applyType` | string |
| `applicationMethod` | list |
| `applicationForm` | string |
| `badges` | list |
| `deadlineText` | string |
| `deadlineDate` | string |
| `isOpenEnded` | boolean |
| `startDate` | string |
| `modifiedDate` | string |
| `postedDate` | null |
| `locationText` | string |
| `workAddress` | string |
| `postcode` | string |
| `latitude` | float |
| `longitude` | float |
| `nearbyTransit` | string |
| `experience` | string |
| `education` | string |
| `employmentType` | string |
| `probationNote` | string |
| `salaryText` | string |
| `salaryNotice` | string |
| `salaryMin` | null |
| `salaryMax` | null |
| `salaryCurrency` | null |
| `salaryPeriod` | null |
| `workSchedule` | null |
| `preferredQualifications` | string |
| `qualifications` | null |
| `jobGrade` | string |
| `workDays` | string |
| `employerQna` | list |
| `contactName` | string |
| `contactPhone` | string |
| `jobCategories` | list |

---

[← All scrapers](../../README.md)
