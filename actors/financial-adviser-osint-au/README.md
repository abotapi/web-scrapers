# Australia Financial Adviser OSINT Scraper

Extract Australian financial adviser records with identity, AFSL, licensee, licence history, qualifications, memberships, CPD, disciplinary records and public reviews where available. Structured, evidence-based data for AI decision models, adviser due diligence and risk analysis.

**[Open Australia Financial Adviser OSINT Scraper on Apify](https://apify.com/abotapi/financial-adviser-osint-au?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~financial-adviser-osint-au/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "names": ["Todd Stanford"], "adviserNumbers": ["222780", "https://www.adviserratings.com.au/adviser/222883/Michael-Williams", "https://moneysmart.gov.au/financial-advice/financial-advisers-register#!id=0229481"], "maxReviewsPerAdviser": 10, "maxItems": 10}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `names` | array | Adviser names |
| `state` | string | State or territory |
| `includeCeased` | boolean | Include ceased advisers |
| `queries` | array | Free-form queries |
| `statusFilter` | string | Status filter |
| `stateFilter` | string | State filter |
| `maxResultsPerQuery` | integer | Max results per query |
| `adviserNumbers` | array | Adviser numbers or profile links |
| `fetchReviewPortal` | boolean | Add review profile |
| `maxReviewsPerAdviser` | integer | Max reviews per adviser |
| `checkLiveRegister` | boolean | Check today's live register |
| `fetchPlannerDirectory` | boolean | Add planner directory profile (office  |
| `fetchAdviserDirectory` | boolean | Add third-party adviser directory cont |
| `maxItems` | integer | Max advisers |
| `excludeAlreadyDelivered` | boolean | Skip advisers already delivered |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/financial-adviser-osint-au?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `asicAdviserNumber` | string |
| `asicAdviserNumberPadded` | string |
| `name` | string |
| `displayName` | string |
| `adviserAbn` | null |
| `adviserSubType` | string |
| `firstProvidedAdviceYear` | integer |
| `status` | string |
| `registrationStatus` | string |
| `locality` | object |
| `localityBasis` | string |
| `currentLocalities` | list |
| `currentAuthorisations` | list |
| `licenceHistory` | list |
| `licenseeCount` | integer |
| `earliestAuthorisationDate` | string |
| `qualifications` | list |
| `memberships` | list |
| `furtherRestrictions` | list |
| `cpdFailureYears` | list |
| `disciplinaryActions` | list |
| `identityConsistent` | boolean |
| `foldNotes` | list |
| `registerRowsFolded` | integer |
| `registerDatasetDate` | string |
| `registerDatasetMonth` | string |
| `query` | string |
| `queryType` | string |
| `adviserName` | string |
| `adviserNumber` | string |
| `roleStatus` | string |
| `licenceName` | string |
| `suburb` | string |
| `state` | string |
| `overallRegistrationStatus` | string |
| `registerDatasetAgeDays` | integer |
| `liveRegister` | object |
| `sources` | list |
| `sourceStatus` | object |
| `sourcesUnavailable` | list |

---

[← All scrapers](../../README.md)
