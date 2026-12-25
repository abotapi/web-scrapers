# IGA Australia Scraper

Scrape IGA Australia grocery and bottle shop products by keyword, category, store or URL. Extract store-specific prices, original prices, specials, unit prices, ingredients, nutrition facts, shelf locations and images. Ideal for grocery price monitoring and competitor analysis.

**[Open IGA Australia Scraper on Apify](https://apify.com/abotapi-labs/iga-online-shop-bottle-shop-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~iga-online-shop-bottle-shop-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "stores": ["Ashcroft's IGA Erskine Park"], "searchTerms": ["milk"], "categories": ["Liquor"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `stores` | array | Stores |
| `searchTerms` | array | Search terms |
| `categories` | array | Categories to browse |
| `brands` | array | Brands |
| `onSpecialOnly` | boolean | Only products on special |
| `minPrice` | number | Minimum price (AUD) |
| `maxPrice` | number | Maximum price (AUD) |
| `sortBy` | string | Sort results by |
| `urls` | array | IGA online shop links |
| `fetchDetails` | boolean | Fetch full product details |
| `maxPages` | integer | Max pages per source |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Exclude already delivered rows |
| `changeScope` | string | Change scope (incremental mode only) |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Expire after missed scans (incremental |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `chatBotToken` | string | Chat bot token |
| `chatBotChatId` | string | Chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi-labs/iga-online-shop-bottle-shop-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `rowKey` | string |
| `productId` | string |
| `sku` | string |
| `url` | string |
| `name` | string |
| `brand` | string |
| `description` | string |
| `currency` | string |
| `price` | string |
| `priceNumeric` | float |
| `wasPrice` | null |
| `wasPriceNumeric` | null |
| `priceLabel` | null |
| `isOnSpecial` | boolean |
| `promotions` | list |
| `promoStartDate` | null |
| `promoEndDate` | null |
| `unitPrice` | string |
| `unitOfMeasure` | object |
| `unitOfSize` | object |
| `sellBy` | string |
| `available` | boolean |
| `categories` | list |
| `categoryBreadcrumb` | string |
| `defaultCategory` | string |
| `categoryId` | string |
| `categoryName` | string |
| `imageUrl` | string |
| `additionalImages` | list |
| `ingredients` | string |
| `nutritionProfiles` | object |
| `servingSize` | null |
| `numberOfServings` | null |
| `aisle` | string |
| `bay` | string |
| `shelf` | string |
| `section` | string |
| `alcoholRestricted` | boolean |
| `isLiquor` | boolean |
| `facets` | list |

---

[← All scrapers](../../README.md)
