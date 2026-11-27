# Asda Scraper

Scrape Asda Groceries (asda.com) products: prices per region, was-prices and Rollback offers, multibuy promotions, price per unit, categories, brands, ratings, dietary flags and per-store stock. Search by keyword, category or brand, or paste search and product links.

**[Open Asda Scraper on Apify](https://apify.com/abotapi/asda-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~asda-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["milk"], "region": "EN", "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `region` | string | Price region |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `categories` | array | Categories |
| `minPrice` | number | Minimum price (GBP) |
| `maxPrice` | number | Maximum price (GBP) |
| `minRating` | number | Minimum rating |
| `onlyOffers` | boolean | Offers only |
| `inStockOnly` | boolean | In stock at my store only |
| `storeId` | integer | Store number |
| `urls` | array | Links to read |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `proxy` | object | Proxy configuration |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/asda-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `objectID` | string |
| `cin` | string |
| `sku_id` | string |
| `name` | string |
| `brand` | string |
| `packSize` | string |
| `sizeDesc` | null |
| `imageId` | string |
| `imageUrl` | string |
| `flavour` | string |
| `countryOfOrigin` | list |
| `keywords` | string |
| `status` | string |
| `displayOnline` | boolean |
| `salesType` | string |
| `productType` | string |
| `skuType` | string |
| `maxQty` | integer |
| `isFrozen` | boolean |
| `isBws` | boolean |
| `isHfss` | boolean |
| `hfssCategory` | string |
| `isSponsored` | boolean |
| `pharmacyRestricted` | boolean |
| `alcoholType` | null |
| `lifestyles` | null |
| `additives` | null |
| `avgRating` | float |
| `ratingCount` | integer |
| `icons` | list |
| `nutritionalInfo` | object |
| `startDate` | string |
| `endDate` | string |
| `label` | null |
| `labelStartDate` | null |
| `labelEndDate` | null |
| `pageTaxonomy` | list |
| `priceZone` | string |
| `currency` | string |
| `price` | float |

---

[← All scrapers](../../README.md)
