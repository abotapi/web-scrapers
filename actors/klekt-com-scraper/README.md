# KLEKT Scraper

Scrape KLEKT (klekt.com) sneaker and streetwear resale listings. Browse products using catalogue filters and extract product names, brands, prices, availability and listing details. Ideal for resale price monitoring, competitor analysis and sneaker market research.

**[Open KLEKT Scraper on Apify](https://apify.com/abotapi/klekt-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~klekt-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "browse", "strategy": "trending", "maxItems": 10, "maxPages": 1, "maxReviewsPerProduct": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Scrape mode |
| `productUrls` | array | Product URLs |
| `strategy` | string | Catalogue section |
| `brand` | string | Brand |
| `brandLine` | string | Brand line / model family |
| `productCategory` | string | Product category |
| `sizeCategory` | string | Size category |
| `sizeMetric` | string | Size system (needed for Size) |
| `size` | string | Size (needs Size system) |
| `boxCondition` | string | Box condition |
| `listingType` | string | Listing type (Used section only) |
| `availability` | string | Availability |
| `priceFrom` | integer | Minimum price (EUR) |
| `priceTo` | integer | Maximum price (EUR) |
| `fetchDetails` | boolean | Fetch product details |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max catalogue pages (Browse mode) |
| `maxReviewsPerProduct` | integer | Max reviews per product |
| `proxy` | object | Proxy configuration |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact update rows (incremental mode  |
| `expireAfterMissedScans` | integer | Expire after N missed full scans (incr |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/klekt-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `type` | string |
| `name` | string |
| `slug` | string |
| `url` | string |
| `size` | string |
| `boxCondition` | string |
| `condition` | string |
| `priceCurrency` | string |
| `imageUrl` | string |
| `likesCount` | integer |
| `brand` | string |
| `sku` | string |
| `description` | string |
| `availability` | string |
| `seller` | string |
| `images` | list |
| `model` | string |
| `colorway` | string |
| `releaseDate` | string |
| `priceAmount` | float |
| `detailScraped` | boolean |
| `reviews` | list |

---

[← All scrapers](../../README.md)
