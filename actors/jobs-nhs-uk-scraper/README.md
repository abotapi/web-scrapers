# NHS Jobs Scraper

Scrape NHS Jobs (nhs.uk) by search filters or URL. Extract 50+ fields including job titles, pay bands, salaries, full descriptions, essential and desirable criteria, PDF attachments, visa sponsorship, DBS requirements, employer details, contacts and application URLs.

**[Open NHS Jobs Scraper on Apify](https://apify.com/abotapi/jobs-nhs-uk-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~jobs-nhs-uk-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "keywords": ["doctor"], "location": "London", "distance": "10", "maxPages": 1, "maxListings": 10, "maxItems": 10, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | 1. Search mode |
| `keywords` | array | Keywords (optional) |
| `location` | string | Location (optional) |
| `distance` | string | Distance (miles) |
| `distanceMiles` | integer | Distance in miles (alias of Distance) |
| `payBands` | array | Pay bands (Agenda for Change  Doctor g |
| `staffGroups` | array | Staff group |
| `contractTypes` | array | Contract type |
| `workingPatterns` | array | Working pattern |
| `payRanges` | array | Pay range (k GBP per year) |
| `employerName` | string | Employer name (optional) |
| `employer` | string | Employer (alias of Employer name) |
| `covidJobsOnly` | boolean | COVID-related roles only |
| `salaryFrom` | integer | Minimum salary (GBP per year) |
| `salaryTo` | integer | Maximum salary (GBP per year) |
| `jobReference` | string | Job reference |
| `sortBy` | string | Sort by |
| `urls` | array | Search URLs (URL mode) |
| `startUrl` | string | Start URL (alias) |
| `startUrls` | array | Start URLs (alias of Search URLs) |
| `maxPages` | integer | Max pages per search |
| `maxListings` | integer | Max listings (total, default 20, 0  un |
| `maxItems` | integer | Max items (alias of Max listings) |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip listings delivered by earlier run |
| `fetchDetails` | boolean | Fetch detail pages (richer data) |
| `enrichDetails` | boolean | Enrich details (alias of Fetch detail  |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/jobs-nhs-uk-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `url` | string |
| `title` | string |
| `referenceNumber` | null |
| `employer` | string |
| `employerWebsite` | string |
| `employerLogoDataUri` | null |
| `location` | string |
| `postcode` | string |
| `addressLine1` | string |
| `addressLine2` | null |
| `addressTown` | string |
| `addressCounty` | null |
| `addressLines` | list |
| `salary` | string |
| `salaryQualifier` | null |
| `salaryMin` | null |
| `salaryMax` | null |
| `salaryPeriod` | null |
| `payScheme` | string |
| `grade` | null |
| `contractType` | string |
| `contractDuration` | null |
| `workingPattern` | string |
| `datePosted` | string |
| `datePostedIso` | string |
| `closingDate` | string |
| `closingDateIso` | string |
| `interviewDate` | null |
| `applyUrl` | string |
| `contactName` | string |
| `contactJobTitle` | null |
| `contactEmail` | string |
| `contactPhone` | null |
| `contactDetails` | object |
| `employerDetails` | object |
| `jobOverviewHtml` | string |
| `jobOverviewText` | string |
| `mainDutiesHtml` | string |
| `mainDutiesText` | null |

---

[← All scrapers](../../README.md)
