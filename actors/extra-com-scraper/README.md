# eXtra Scraper

Scrape eXtra electronics and appliances across Saudi Arabia, Bahrain and Oman by keyword, brand, category or URL. Extract English/Arabic names, prices, discounts, city-level stock, images, ratings, review counts, specifications, warranties and seller details.

**[Open eXtra Scraper on Apify](https://apify.com/abotapi/extra-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~extra-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "locale": "en-sa", "searchTerms": ["tv"], "minRating": "0", "sortBy": "relevance", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `locale` | string | Storefront (country / language) |
| `searchTerms` | array | Search keywords |
| `categoryCode` | string | Category code |
| `brand` | string | Brand |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `inStockOnly` | boolean | In stock only |
| `minRating` | string | Minimum average rating |
| `sortBy` | string | Sort by |
| `urls` | array | Extra.com URLs |
| `fetchDetails` | boolean | Fetch full detail |
| `maxReviews` | integer | Max customer reviews per product |
| `maxPages` | integer | Max pages per search/URL |
| `maxItems` | integer | Max products |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/extra-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `productCode` | string |
| `sku` | string |
| `mpn` | string |
| `modelNumber` | string |
| `barCode` | list |
| `gtin` | string |
| `url` | string |
| `urlEn` | string |
| `urlAr` | string |
| `name` | string |
| `nameEn` | string |
| `nameAr` | string |
| `title` | string |
| `summaryEn` | string |
| `summaryAr` | string |
| `description` | string |
| `brand` | string |
| `brandEn` | string |
| `brandAr` | string |
| `categoryPath` | list |
| `categoryEn` | list |
| `categoryAr` | list |
| `familyEn` | string |
| `subFamilyEn` | string |
| `breadcrumb` | list |
| `image` | string |
| `imageUrl` | list |
| `imageGallery` | list |
| `price` | integer |
| `wasPrice` | integer |
| `currency` | string |
| `discountPercentage` | float |
| `installmentAmount` | float |
| `cashbackValue` | null |
| `availability` | string |
| `inStockFlag` | boolean |
| `inStockCities` | list |
| `cfsAvailableCities` | null |
| `comingSoon` | boolean |
| `preorder` | boolean |

---

[← All scrapers](../../README.md)
