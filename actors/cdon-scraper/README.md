# CDON Scraper

Scrape CDON (cdon.se, cdon.no, cdon.dk, cdon.fi) marketplace products in Sweden, Norway, Denmark and Finland: prices, original prices, stock, barcodes, specifications, ratings, variants, delivery times and seller details. Search by keyword or paste category, brand, seller and product links.

**[Open CDON Scraper on Apify](https://apify.com/abotapi/cdon-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~cdon-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["iphone"], "market": "SE", "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "maxResults": 10, "maxReviews": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `searchQueries` | array | Search queries (alias of Search terms) |
| `market` | string | Market |
| `sortBy` | string | Sort by |
| `sort` | string | Sort (alias of Sort by) |
| `brands` | array | Brands |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `minRating` | number | Minimum rating |
| `minDiscount` | integer | Minimum discount (%) |
| `urls` | array | Links to read |
| `startUrls` | array | Start URLs (alias of Links) |
| `fetchDetails` | boolean | Fetch product details |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxResults` | integer | Max results (alias of Max items) |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `maxReviews` | integer | Max reviews per product |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products returned by earlier runs |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/cdon-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `articleId` | string |
| `shopArticleId` | string |
| `productId` | string |
| `legacyArticleId` | null |
| `sku` | string |
| `gtin` | string |
| `title` | string |
| `brand` | string |
| `brandSlug` | string |
| `slug` | string |
| `url` | string |
| `category` | string |
| `categoryIds` | list |
| `categoryPath` | list |
| `breadcrumbs` | list |
| `price` | integer |
| `originalPrice` | integer |
| `discountPercentage` | float |
| `currency` | string |
| `priceFormatted` | string |
| `originalPriceFormatted` | string |
| `inStock` | boolean |
| `stock` | integer |
| `status` | string |
| `publishState` | string |
| `image` | string |
| `images` | list |
| `description` | string |
| `properties` | list |
| `specifications` | object |
| `rating` | null |
| `reviewsCount` | null |
| `reviews` | null |
| `ratingDistribution` | null |
| `variants` | list |
| `variationalProperties` | list |
| `badges` | list |
| `classifications` | list |
| `shippingMinDays` | integer |

---

[← All scrapers](../../README.md)
