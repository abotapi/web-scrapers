# StepStone Germany Scraper

Scrape StepStone.de job listings by keyword, location, filters or URL. Extract 35+ fields including job titles, employers, logos, locations, posting dates and home-office status. Optional enrichment adds full descriptions, GPS coordinates, employment types and company profiles.

**[Open StepStone Germany Scraper on Apify](https://apify.com/abotapi/stepstone-de?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~stepstone-de/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "locations": ["Berlin"], "workType": "any", "contractType": "any", "datePosted": "0", "workFromHome": "any", "jobLanguage": "any", "experienceLevel": "any", "applyMethod": "any", "radius": "0", "sortBy": "relevance", "maxListings": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "DE"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `locations` | array | Locations |
| `keywords` | string | Keywords |
| `workType` | string | Working hours (Arbeitszeit) |
| `contractType` | string | Contract type (Vertragsart) |
| `datePosted` | string | Posted within (days) |
| `workFromHome` | string | Home office |
| `jobLanguage` | string | Job ad language |
| `experienceLevel` | string | Experience level |
| `applyMethod` | string | How you apply |
| `radius` | string | Search radius (km) |
| `sortBy` | string | Sort by |
| `discipline` | string | Discipline |
| `sector` | string | Sector ID |
| `skillIds` | array | Skill IDs |
| `cityId` | string | City ID |
| `urls` | array | Search, company or job URLs |
| `fetchDetails` | boolean | Fetch full job details |
| `maxListings` | integer | Max jobs |
| `maxItems` | integer | Max items (alias) |
| `maxPages` | integer | Max pages per search |
| `excludeAlreadyDelivered` | boolean | Skip jobs already returned by earlier  |
| `maxResidentialRequests` | integer | Residential request cap |
| `proxy` | object | Proxy |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/stepstone-de?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `rowType` | string |
| `brand` | string |
| `backend` | string |
| `sourceSearchUrl` | string |
| `jobId` | integer |
| `harmonisedId` | string |
| `jobUrl` | string |
| `applyUrl` | string |
| `sourceSite` | string |
| `title` | string |
| `datePosted` | string |
| `publishFromDate` | string |
| `publishToDate` | string |
| `employer` | object |
| `location` | object |
| `salary` | object |
| `companyId` | integer |
| `companyName` | string |
| `companyUrl` | string |
| `companyLogoUrl` | string |
| `isAnonymous` | boolean |
| `postCode` | null |
| `unifiedSalary` | null |
| `section` | string |
| `topLabels` | list |
| `metaData` | object |
| `hasFuturePosting` | null |
| `cvToJobScore` | null |
| `workFromHome` | null |
| `labels` | list |
| `skills` | list |
| `textSnippet` | string |
| `crossPostedCount` | integer |
| `isSponsored` | boolean |
| `isHighlighted` | boolean |
| `isTopJob` | boolean |
| `isTrafficFromPartner` | boolean |
| `partnership` | object |
| `travelTime` | null |
| `description` | null |

---

[← All scrapers](../../README.md)
