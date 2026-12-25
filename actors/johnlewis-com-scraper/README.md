# John Lewis Scraper

Scrape John Lewis (johnlewis.com) products: prices and price history, promotions, colour and size variants, stock, delivery options, specifications, EAN, images, categories and ratings. Search by keyword or paste search, category, brand, product and sitemap links, with price and rating filters.

**[Open John Lewis Scraper on Apify](https://apify.com/abotapi/johnlewis-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~johnlewis-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["laptop"], "sortBy": "relevance", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "GB"}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `minRating` | number | Minimum rating |
| `onlyOffers` | boolean | Offers only |
| `inStockOnly` | boolean | In stock only |
| `includeUnavailableProducts` | boolean | Include unavailable products |
| `urls` | array | Links to read |
| `targets` | array | Targets (links, keywords or brand name |
| `fetchDetails` | boolean | Fetch product details |
| `maxReviews` | integer | Max reviews per product |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxPagesPerTarget` | integer | Max pages per target |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `chatBotToken` | string | Chat bot token |
| `chatBotChatId` | string | Chat bot chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/johnlewis-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `productId` | string |
| `title` | string |
| `brand` | string |
| `url` | string |
| `canonicalURL` | string |
| `description` | string |
| `productTypeHierarchy` | string |
| `sellingProductType` | string |
| `averageRating` | null |
| `reviewCount` | integer |
| `ratingPercentage` | null |
| `mainImageUrl` | string |
| `imageUrls` | list |
| `defaultSkuId` | string |
| `defaultVariantId` | string |
| `currency` | string |
| `priceMin` | float |
| `priceMax` | float |
| `priceDisplay` | string |
| `previousPrice` | null |
| `discountPercent` | null |
| `reductionHistory` | list |
| `promotions` | list |
| `messaging` | list |
| `outOfStock` | boolean |
| `availableToOrder` | boolean |
| `unavailableReason` | null |
| `preOrder` | null |
| `futureAvailability` | null |
| `isInStoreOnly` | boolean |
| `isOutlet` | boolean |
| `isProductSet` | boolean |
| `ageRestriction` | integer |
| `attributes` | list |
| `specifications` | list |
| `breadcrumbs` | list |
| `categoryPath` | string |
| `fulfilmentOptions` | list |
| `deliveryInfo` | object |

---

[← All scrapers](../../README.md)
