# CellphoneS Scraper

Scrape CellphoneS (cellphones.com.vn) electronics by keyword or URL. Filter by province, category, brand and price. Extract product names, tiered prices, stock, promotions, ratings, descriptions, image galleries and full specifications.

**[Open CellphoneS Scraper on Apify](https://apify.com/abotapi/vinted-fr-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~vinted-fr-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "queries": ["iphone 16"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": false}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `queries` | array | Search keywords |
| `province` | integer | Province ID (optional) |
| `categoryIds` | array | Category IDs (optional) |
| `manufacturerIds` | array | Manufacturer IDs (optional) |
| `minPrice` | integer | Minimum price (VND) |
| `maxPrice` | integer | Maximum price (VND) |
| `sortBy` | string | Sort |
| `inStockOnly` | boolean | In-stock items only |
| `urls` | array | Product links |
| `fetchDetails` | boolean | Fetch item detail (description, specs, |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/vinted-fr-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `recordType` | string |
| `productId` | integer |
| `sku` | string |
| `name` | string |
| `productCondition` | string |
| `url` | string |
| `urlPath` | string |
| `price` | integer |
| `originalPrice` | null |
| `currency` | string |
| `stockAvailable` | integer |
| `thumbnail` | string |
| `viewCount` | integer |
| `promotionInformation` | string |
| `deliveryBadge` | object |
| `sticker` | object |
| `defaultBundleDiscount` | null |
| `provinceId` | integer |
| `searchKeyword` | string |
| `position` | integer |
| `flashSaleTypes` | list |
| `isParent` | null |
| `rootPrice` | integer |
| `smemPrice` | integer |
| `snewPrice` | integer |
| `specialPrice` | integer |
| `svipPrice` | integer |
| `categoryBreadcrumbs` | list |
| `categoryName` | string |
| `scrapedAt` | string |
| `description` | string |
| `brand` | string |
| `mpn` | string |
| `imageUrls` | list |
| `imageCount` | integer |
| `availability` | string |
| `rating` | float |
| `ratingCount` | integer |
| `reviews` | list |

---

[← All scrapers](../../README.md)
