# Treatwell UK Scraper

Scrape Treatwell UK salons, spas and barbers by city, treatment or URL. Extract ratings, addresses, GPS coordinates, phone numbers, opening hours, images, service menus with prices, amenities, staff details and customer reviews. Supports venue and search result URLs.

**[Open Treatwell UK Scraper on Apify](https://apify.com/abotapi/treatwell-co-uk-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~treatwell-co-uk-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "locations": ["London"], "treatments": ["Haircuts and hairdressing"], "sortBy": "RECOMMENDED", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `locations` | array | Locations |
| `treatments` | array | Treatments |
| `sortBy` | string | Sort results by |
| `minRating` | number | Minimum rating |
| `minReviews` | integer | Minimum review count |
| `urls` | array | Venue and results page links |
| `fetchDetails` | boolean | Include full details (menu, staff, pho |
| `maxReviews` | integer | Max reviews per venue |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy connection |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/treatwell-co-uk-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `venueId` | integer |
| `basicInfo` | object |
| `name` | string |
| `businessName` | string |
| `url` | string |
| `placeUrl` | string |
| `businessType` | string |
| `category` | string |
| `subCategory` | string |
| `tags` | list |
| `address` | string |
| `street` | string |
| `city` | string |
| `region` | string |
| `country` | string |
| `countryCode` | string |
| `postalCode` | string |
| `latitude` | float |
| `longitude` | float |
| `coordinates` | object |
| `location` | object |
| `rating` | object |
| `ratingValue` | float |
| `reviewCount` | integer |
| `ratingDimensions` | list |
| `imageUrl` | string |
| `images` | list |
| `openingHours` | list |
| `descriptionHtml` | string |
| `descriptionText` | string |
| `descriptionMarkdown` | string |
| `treatmentGroup` | string |
| `source` | string |
| `services` | list |
| `allServices` | list |
| `treatments` | list |
| `topTreatments` | list |
| `priceFrom` | integer |
| `priceTo` | integer |
| `priceRange` | string |

---

[← All scrapers](../../README.md)
