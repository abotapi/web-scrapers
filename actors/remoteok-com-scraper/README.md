# RemoteOK Scraper

Scrape RemoteOK (remoteok.com) job listings by keyword or URL. Extract job titles, companies, locations, remote work details, skills and tags, salary ranges when available, full descriptions, listing URLs and metadata. Returns clean, structured data for job market research.

**[Open RemoteOK Scraper on Apify](https://apify.com/abotapi/remoteok-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~remoteok-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["all jobs"], "sortBy": "posted-desc", "maxItems": 10, "maxResults": 10, "maxPages": 1, "proxy": {"useApifyProxy": true, "apifyProxyGroups": []}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Input mode |
| `searchTerms` | array | Search terms |
| `startUrls` | array | RemoteOK URLs |
| `tags` | array | Require tags |
| `companies` | array | Company filters |
| `locations` | array | Location filters |
| `minSalary` | integer | Minimum salary |
| `maxSalary` | integer | Maximum salary |
| `postedWithinDays` | integer | Posted within days |
| `sortBy` | string | Sort order |
| `requireSalary` | boolean | Require salary |
| `keywordFilter` | string | Keyword filter |
| `includeUnverified` | boolean | Include unverified listings |
| `filterNonTech` | boolean | Technical roles only |
| `includeDescriptionText` | boolean | Include cleaned description text |
| `includeRawFields` | boolean | Include raw source fields |
| `maxItems` | integer | Max items |
| `maxResults` | integer | Max results (alias of Max items) |
| `maxPages` | integer | Max pages |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip jobs already delivered |
| `maxNotifyJobs` | integer | Max jobs to export per connector |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |
| `webhookUrl` | string | Webhook URL |
| `webhookSecret` | string | Webhook signing secret |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/remoteok-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `slug` | string |
| `id` | string |
| `epoch` | integer |
| `date` | string |
| `company` | string |
| `company_logo` | null |
| `position` | string |
| `tags` | list |
| `description` | string |
| `location` | string |
| `salary_min` | integer |
| `salary_max` | integer |
| `apply_url` | string |
| `original` | boolean |
| `logo` | string |
| `url` | string |
| `jobId` | string |
| `title` | string |
| `companyName` | string |
| `locationText` | string |
| `rawLocation` | string |
| `descriptionText` | string |
| `tagCount` | integer |
| `applyUrl` | string |
| `sourceUrl` | string |
| `sourceType` | string |
| `searchTerm` | null |
| `postedAt` | string |
| `postedEpoch` | integer |
| `postedAgeDays` | integer |
| `salaryMid` | integer |
| `hasSalary` | boolean |
| `companyLogoUrl` | null |
| `scrapedAt` | string |
| `source` | string |
| `source_url` | string |
| `company_name` | string |
| `company_slug` | string |
| `company_url` | string |
| `company_logo_url` | null |

---

[← All scrapers](../../README.md)
