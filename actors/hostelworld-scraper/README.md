# Hostelworld Scraper

Scrape Hostelworld hostels, hotels, guesthouses, B&Bs, apartments and campsites by city, property URL or ID. Extract prices, ratings, room details, facilities, full guest reviews, Linkups events and attendee information for travel research and accommodation analysis.

**[Open Hostelworld Scraper on Apify](https://apify.com/abotapi/hostelworld-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~hostelworld-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "locations": ["Berlin"], "propertyType": "hostel", "sortBy": "recommended", "maxItems": 10, "maxPages": 1, "maxReviewsPerProperty": 10, "reviewSort": "newest", "currency": "EUR", "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Input mode |
| `locations` | array | Locations |
| `propertyType` | string | Property type |
| `district` | string | District / neighbourhood (optional) |
| `sortBy` | string | Sort listings |
| `startUrls` | array | URLs |
| `propertyIds` | array | Property IDs |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max search pages per location |
| `includeDetails` | boolean | Property details (charged per property |
| `includeReviews` | boolean | Reviews (charged per review) |
| `maxReviewsPerProperty` | integer | Max reviews per property |
| `reviewSort` | string | Review sort order |
| `allLanguages` | boolean | All review languages |
| `includeEvents` | boolean | Linkups events (charged per event) |
| `eventsDaysAhead` | integer | Events window (days ahead) |
| `eventsPageSize` | integer | Max events per property |
| `includePeople` | boolean | Who's going (included with details) |
| `reviewsOnly` | boolean | Output reviews only |
| `currency` | string | Currency |
| `proxy` | object | Proxy |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/hostelworld-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `type` | string |
| `reviewId` | string |
| `reviewDate` | string |
| `ratingOverall` | integer |
| `ratingValue` | integer |
| `ratingSafety` | integer |
| `ratingLocation` | integer |
| `ratingStaff` | integer |
| `ratingAtmosphere` | integer |
| `ratingCleanliness` | integer |
| `ratingFacilities` | integer |
| `reviewText` | string |
| `liked` | null |
| `disliked` | null |
| `ownerReply` | null |
| `recommended` | null |
| `languageCode` | string |
| `isMachineTranslated` | boolean |
| `reviewerNickname` | string |
| `reviewerNumberOfReviews` | string |
| `reviewerNationality` | string |
| `travellerGroupType` | null |
| `travellerAgeRange` | string |
| `propertyId` | integer |
| `propertyName` | string |
| `propertyUrl` | string |
| `propertyAvgRating` | float |
| `city` | string |
| `country` | string |
| `sourceMode` | string |
| `sourceQuery` | null |
| `sourceUrl` | null |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
