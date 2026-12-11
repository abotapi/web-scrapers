# Foodstuffs NZ Scraper

Scrape New World and PAK'nSAVE (Foodstuffs NZ) groceries by keyword, category, store or URL. Extract store-specific shelf prices, loyalty card prices, unit prices, promotions, categories, barcodes, ingredients, allergens, nutrition information and product images.

**[Open Foodstuffs NZ Scraper on Apify](https://apify.com/abotapi-labs/new-world-paknsave-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~new-world-paknsave-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "banner": "both", "stores": ["New World Thorndon", "PAK'nSAVE Moorhouse"], "searchTerms": ["milk"], "categories": ["Fruit & Vegetables > Fruit"], "sortBy": "popularity", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `banner` | string | Banner |
| `stores` | array | Stores |
| `searchTerms` | array | Search terms |
| `categories` | array | Categories to browse |
| `brands` | array | Brands |
| `onPromotionOnly` | boolean | Only products on promotion |
| `minPrice` | number | Minimum price (NZD) |
| `maxPrice` | number | Maximum price (NZD) |
| `sortBy` | string | Sort results by |
| `urls` | array | New World and PAK'nSAVE links |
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

Full details on the [scraper page](https://apify.com/abotapi-labs/new-world-paknsave-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `rowKey` | string |
| `productId` | string |
| `banner` | string |
| `bannerName` | string |
| `storeId` | string |
| `storeName` | string |
| `url` | string |
| `name` | string |
| `brand` | string |
| `displayName` | string |
| `description` | string |
| `sku` | string |
| `unitOfMeasure` | string |
| `saleType` | string |
| `currency` | string |
| `price` | integer |
| `priceNzd` | float |
| `nonLoyaltyCardPrice` | integer |
| `clubPrice` | null |
| `clubPriceNzd` | null |
| `unitPrice` | object |
| `onPromotion` | boolean |
| `promotions` | list |
| `promoEndDate` | null |
| `priceValidity` | null |
| `marketingInitiatives` | null |
| `weighable` | null |
| `availability` | list |
| `inStore` | boolean |
| `online` | boolean |
| `restrictedFlag` | boolean |
| `liquorFlag` | boolean |
| `tobaccoFlag` | boolean |
| `originRegulated` | boolean |
| `originStatement` | null |
| `cateredFlag` | boolean |
| `inStoreMadeProduct` | boolean |
| `categoryLevel0` | string |
| `categoryLevel1` | string |
| `categoryLevel2` | string |

---

[← All scrapers](../../README.md)
