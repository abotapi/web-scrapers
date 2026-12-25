# Comparably Scraper

Scrape Comparably (comparably.com) company profiles by name or URL. Extract employee ratings, culture scores, CEO approval, reviews, salaries, awards, revenue, headquarters and company details. Export structured data to JSON, CSV or Excel for employer research and competitor analysis.

**[Open Comparably Scraper on Apify](https://apify.com/abotapi/comparably-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~comparably-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "companies": ["Google", "Microsoft"], "maxReviews": 10, "maxCompanies": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "US"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Start mode |
| `companies` | array | Company names |
| `urls` | array | Company URLs |
| `includeReviews` | boolean | Include reviews |
| `maxReviews` | integer | Max reviews per company |
| `maxReviewPages` | integer | Max review pages per company |
| `includeSalaries` | boolean | Include salaries |
| `maxCompanies` | integer | Max companies |
| `proxy` | object | Proxy configuration |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/comparably-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `companyId` | integer |
| `slug` | string |
| `url` | string |
| `name` | string |
| `fullName` | string |
| `mission` | string |
| `website` | string |
| `phone` | null |
| `address` | string |
| `revenue` | integer |
| `logo` | string |
| `backgroundUrl` | string |
| `employeeParticipantCount` | null |
| `totalRatingsCount` | integer |
| `lastModifiedDate` | string |
| `isClaimedCompany` | boolean |
| `isPremiumCompany` | null |
| `overallRating` | float |
| `letterGrade` | null |
| `isChoiceEmployer` | null |
| `cultureScore` | null |
| `cultureGrade` | null |
| `cultureScoreLabel` | null |
| `totalAnswers` | null |
| `lastAnswerLabel` | null |
| `ceoName` | string |
| `ceoScore` | null |
| `ceoTotalScore` | null |
| `ceoImageUrl` | string |
| `metroName` | null |
| `metroGrade` | null |
| `metroScoreLabel` | null |
| `topDimensions` | list |
| `bottomDimensions` | list |
| `awardsCount` | integer |
| `owner` | null |
| `metro` | null |
| `awards` | list |
| `relatedCompanies` | list |
| `reviews` | list |

---

[← All scrapers](../../README.md)
