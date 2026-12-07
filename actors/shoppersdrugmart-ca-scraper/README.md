# Shoppers Drug Mart Scraper

Scrape Shoppers Drug Mart (shoppersdrugmart.ca) in Canada: product prices, sale prices, stock levels, PC Optimum points, ratings, variants, image galleries and store details with hours, phone and location. Search by keyword, browse categories, or paste links.

**[Open Shoppers Drug Mart Scraper on Apify](https://apify.com/abotapi/shoppersdrugmart-ca-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~shoppersdrugmart-ca-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["shampoo"], "sortBy": "relevance", "storeLocations": ["Toronto"], "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `categories` | array | Category ids or links |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `minPrice` | integer | Min price (CAD) |
| `maxPrice` | integer | Max price (CAD) |
| `minRating` | integer | Min star rating |
| `promotions` | array | Promotions |
| `collections` | array | Collections |
| `inStockOnly` | boolean | In stock only |
| `storeLocations` | array | Store locations |
| `storeRadiusKm` | integer | Store search radius (km) |
| `urls` | array | Links |
| `fetchDetails` | boolean | Fetch product details |
| `includeListingRows` | boolean | Add a listing summary row per search |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per search or link |
| `proxy` | object | Proxy configuration |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/shoppersdrugmart-ca-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `productId` | string |
| `code` | string |
| `baseProduct` | string |
| `name` | string |
| `brandName` | string |
| `price` | float |
| `wasPrice` | null |
| `currency` | string |
| `formattedPrice` | string |
| `isOnSale` | boolean |
| `taxInfo` | string |
| `badges` | list |
| `stockStatus` | string |
| `stockText` | null |
| `inStock` | boolean |
| `isOutOfStock` | boolean |
| `maxAddToCartQuantity` | integer |
| `unitOfMeasure` | string |
| `pricingUnits` | object |
| `packageSizing` | null |
| `pcOptimumDeal` | string |
| `averageRating` | float |
| `reviewCount` | integer |
| `hasVariants` | boolean |
| `sponsored` | boolean |
| `url` | string |
| `image` | string |
| `categoryId` | null |
| `categoryName` | null |
| `breadcrumb` | null |
| `listingTotalResults` | integer |
| `query` | string |
| `sourceUrl` | string |
| `position` | integer |
| `scrapedAt` | string |
| `brandCode` | string |
| `brandUrl` | string |
| `description` | string |
| `descriptionText` | string |

---

[← All scrapers](../../README.md)
