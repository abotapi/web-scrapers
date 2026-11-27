# Planity Scraper

Scrape Planity (planity.com) beauty salons across France, including hairdressers, barbers, nail salons and spas. Extract business names, addresses, phone numbers, opening hours, ratings, customer reviews, photos and booking availability signals for lead generation and market research.

**[Open Planity Scraper on Apify](https://apify.com/abotapi/planity-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~planity-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "locations": ["Paris"], "category": "coiffeur", "sortBy": "relevance", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | What do you want to scrape |
| `locations` | array | Locations |
| `category` | string | Category |
| `searchText` | string | Name filter |
| `minRating` | number | Minimum rating |
| `sortBy` | string | Sort by |
| `urls` | array | Planity links |
| `fetchDetails` | boolean | Add salon details |
| `maxReviews` | integer | Max reviews per salon |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/planity-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `object_id` | string |
| `name` | string |
| `slug` | string |
| `url` | string |
| `description` | string |
| `type` | string |
| `main_type` | string |
| `types` | string |
| `pl_categories` | list |
| `phone` | string |
| `phone_number` | string |
| `address` | object |
| `street` | string |
| `city` | string |
| `postal_code` | string |
| `postalCode` | string |
| `country_code` | string |
| `latitude` | float |
| `longitude` | float |
| `location` | object |
| `geoloc` | object |
| `language` | string |
| `opening_hours` | string |
| `pictures` | list |
| `rating` | float |
| `ratingAverage` | float |
| `global_rating` | float |
| `global_average` | integer |
| `ratings_count` | integer |
| `ratingCount` | integer |
| `reviewCount` | integer |
| `reviews` | list |
| `place_id` | string |
| `parent_place_id` | string |
| `pl_status` | integer |
| `_pl_status` | integer |
| `campaign_sms_sender` | string |
| `has_availabilities` | integer |
| `has_cm` | boolean |
| `has_pos` | integer |

---

[← All scrapers](../../README.md)
