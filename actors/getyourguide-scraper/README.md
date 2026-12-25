# GetYourGuide Scraper

Scrape GetYourGuide (getyourguide.com) tours and activities by keyword, city or URL. Extract prices, discounts, ratings, duration, languages, providers, categories, highlights, GPS coordinates, images and traveler reviews with photos and provider replies.

**[Open GetYourGuide Scraper on Apify](https://apify.com/abotapi/getyourguide-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~getyourguide-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "queries": ["paris"], "sortBy": "popularity", "minRating": "0", "maxPages": 1, "maxItems": 10, "maxReviewsPerActivity": 10, "minReviewRating": "0", "currency": "USD", "language": "en-US", "proxy": {"useApifyProxy": true}, "changeScope": "all", "maxResults": 10, "limit": 10, "maxReviewsPerItem": 10}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `queries` | array | Search queries |
| `sortBy` | string | Sort by |
| `minRating` | string | Minimum rating |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `country` | string | Country |
| `minReviews` | integer | Minimum review count |
| `languages` | array | Tour languages |
| `durations` | array | Duration |
| `freeCancellationOnly` | boolean | Free cancellation only |
| `skipTheLineOnly` | boolean | Skip-the-line only |
| `urls` | array | Links |
| `fetchDetails` | boolean | Fetch full activity details |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `maxReviewsPerActivity` | integer | Max reviews per activity |
| `minReviewRating` | string | Minimum review rating |
| `reviewLanguages` | array | Review languages |
| `reviewTravelerTypes` | array | Traveler types |
| `reviewsWithTextOnly` | boolean | Only reviews with written text |
| `currency` | string | Currency |
| `language` | string | Site language |
| `proxy` | object | Proxy configuration |
| `proxyConfiguration` | object | Proxy configuration (alias) |
| `excludeAlreadyDelivered` | boolean | Skip items delivered by earlier runs |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Slim UPDATED and EXPIRED rows (increme |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `startUrls` | array | Start URLs (alias) |
| `locationUrls` | array | Location URLs (alias) |
| `activityUrls` | array | Activity URLs (alias) |
| `startUrl` | string | Start URL (alias) |
| `search` | array | Search (alias) |
| `searchQueries` | array | Search queries (alias) |
| `maxResults` | integer | Max results (alias) |
| `limit` | integer | Limit (alias) |
| `maxResultsPerSearch` | integer | Max results per search (alias) |
| `maxReviewsPerItem` | integer | Max reviews per item (alias) |
| `includeReviews` | boolean | Include reviews (compatibility) |
| `platforms` | array | Platforms (compatibility) |
| `compact` | boolean | Compact rows |
| `excludeEmptyFields` | boolean | Exclude empty fields |
| `descriptionMaxLength` | integer | Description max length |
| `maxConcurrency` | integer | Max concurrency (compatibility) |
| `saveDebugFiles` | boolean | Save debug files (compatibility) |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/getyourguide-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `type` | string |
| `source` | string |
| `activityId` | integer |
| `title` | string |
| `url` | string |
| `description` | string |
| `priceFrom` | float |
| `originalPrice` | null |
| `priceFromFormatted` | string |
| `discountPercent` | integer |
| `priceCurrency` | string |
| `priceUnit` | string |
| `rating` | float |
| `reviewCount` | integer |
| `duration` | string |
| `durationText` | string |
| `freeCancellation` | boolean |
| `skipTheLine` | boolean |
| `mustBookOnline` | boolean |
| `badges` | list |
| `categories` | list |
| `highlights` | list |
| `languages` | null |
| `supplier` | string |
| `availability` | string |
| `nextAvailableAt` | string |
| `imageUrl` | string |
| `images` | list |
| `city` | string |
| `cityId` | integer |
| `position` | integer |
| `isBestseller` | boolean |
| `bookedIn24Hours` | integer |
| `bookedYesterdayText` | string |
| `audioGuide` | null |
| `pickupAvailable` | boolean |
| `wheelchairAccessible` | boolean |
| `privateGroup` | boolean |
| `searchQuery` | string |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
