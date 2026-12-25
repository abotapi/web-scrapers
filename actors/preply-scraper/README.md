# Preply Scraper

Scrape Preply (preply.com) online tutor profiles by subject, filters or URL. Extract hourly rates, ratings, student reviews, lessons taught, languages, subjects, education, certificates and tutor availability. Ideal for tutor research, price comparison and market analysis.

**[Open Preply Scraper on Apify](https://apify.com/abotapi/preply-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~preply-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "subjects": ["english"], "sortBy": "relevance", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | What do you want to scrape |
| `subjects` | array | Subjects |
| `subject` | string | Subject (single) |
| `searchText` | string | Keyword within the subject |
| `specialties` | array | Specialties |
| `sortBy` | string | Sort by |
| `minPrice` | integer | Minimum price per hour (USD) |
| `maxPrice` | integer | Maximum price per hour (USD) |
| `priceRange` | string | Price range (text) |
| `countryOfBirth` | string | Tutor country of birth |
| `alsoSpeaks` | string | Tutor also speaks |
| `nativeSpeaker` | boolean | Native speakers only |
| `certifiedOnly` | boolean | Certified teachers only |
| `superTutorsOnly` | boolean | Super Tutors only |
| `urls` | array | Preply links |
| `fetchDetails` | boolean | Add profile details |
| `maxReviews` | integer | Max reviews per tutor |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `maxTutors` | integer | Max tutors (alias) |
| `proxy` | object | Proxy |
| `excludeAlreadyDelivered` | boolean | Skip tutors returned by earlier runs |
| `baselineDatasetId` | string | Start from an existing dataset (increm |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact update rows (incremental mode  |
| `expireAfterMissedScans` | integer | Expire after N missed full scans (incr |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/preply-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | integer |
| `position` | integer |
| `publicUrl` | string |
| `canonicalUrl` | string |
| `fullName` | string |
| `firstName` | string |
| `avatarUrl` | string |
| `isOnline` | boolean |
| `lastSeen` | string |
| `dateJoined` | string |
| `timezone` | string |
| `headline` | string |
| `shortBio` | string |
| `countryOfBirth` | string |
| `countryCode` | string |
| `countryFlagUrl` | string |
| `teachingType` | string |
| `isSuperTutor` | boolean |
| `isProfessionalTutor` | boolean |
| `verifiedTutor` | boolean |
| `isVolunteer` | boolean |
| `attributes` | list |
| `averageScore` | integer |
| `lessonRatingAverageScore` | integer |
| `numberReviews` | integer |
| `activeStudentsCount` | integer |
| `totalLessons` | integer |
| `yearsOfExperience` | integer |
| `preplyTenureYears` | integer |
| `responseTime` | float |
| `lessonsBookedLast48h` | integer |
| `recentLeadsAmount` | integer |
| `hasAvailability` | boolean |
| `price` | integer |
| `currencyCode` | string |
| `priceTrial` | integer |
| `seoPriceUsd` | integer |
| `subjects` | list |
| `subjectPopularityNudge` | null |
| `topLessonsBadge` | string |

---

[← All scrapers](../../README.md)
