# Carrefour UAE Scraper

Scrape Carrefour UAE (carrefouruae.com) products in English and Arabic. Extract prices, discounts, promotions, stock, barcodes, ingredients, nutrition, origin, images and categories. Search by keyword, category or URL, including product, search and sitemap links.

**[Open Carrefour UAE Scraper on Apify](https://apify.com/abotapi/carrefouruae-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~carrefouruae-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["milk"], "language": "en", "sortBy": "relevance", "delivery": "any", "sellerType": "all", "maxPages": 1, "maxItems": 10, "descriptionFormat": "all", "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `categories` | array | Categories |
| `language` | string | Language |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `originCountries` | array | Countries of origin |
| `dealsOnly` | boolean | Today's deals only |
| `fulfilledByCarrefour` | boolean | Fulfilled by Carrefour only |
| `delivery` | string | Delivery speed |
| `sellerType` | string | Seller type |
| `minPrice` | number | Minimum price (AED) |
| `maxPrice` | number | Maximum price (AED) |
| `minDiscount` | integer | Minimum discount (%) |
| `inStockOnly` | boolean | In stock only |
| `onSaleOnly` | boolean | On sale only |
| `excludeSponsored` | boolean | Skip sponsored placements |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Fetch full product details |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `compact` | boolean | Compact rows |
| `excludeEmptyFields` | boolean | Leave out empty fields |
| `descriptionFormat` | string | Description format |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products already delivered by ear |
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

Full details on the [scraper page](https://apify.com/abotapi/carrefouruae-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `id` | string |
| `productId` | string |
| `title` | string |
| `brand` | string |
| `sellingPrice` | float |
| `markedPrice` | float |
| `currency` | string |
| `discountPercentage` | null |
| `discountValue` | null |
| `discountText` | null |
| `promotionTag` | null |
| `badges` | list |
| `unitPrice` | null |
| `unitPriceMeasureText` | null |
| `packSize` | string |
| `stockLevelStatus` | string |
| `inStock` | boolean |
| `maxToOrder` | integer |
| `orderThresholdMin` | integer |
| `orderThresholdMax` | integer |
| `isSoldByWeight` | boolean |
| `quantityTypeKey` | string |
| `shopId` | string |
| `shopName` | string |
| `offerId` | string |
| `productType` | string |
| `categoryIds` | list |
| `imageUrl` | string |
| `images` | list |
| `url` | string |
| `isExpress` | boolean |
| `isSponsored` | boolean |
| `deliverySlotText` | string |
| `sku` | string |
| `barcode` | string |
| `brandCode` | string |
| `effectiveUnitPrice` | float |
| `availableQuantity` | integer |
| `description` | string |

---

[← All scrapers](../../README.md)
