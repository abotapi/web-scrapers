# Tesco Scraper

Scrape Tesco (tesco.com, tesco.ie) products: prices, unit prices, Clubcard and multibuy offers, ingredients, allergens, nutrition, images, departments, availability, seller and customer reviews. Search by keyword or paste search, department, offer and product links.

**[Open Tesco Scraper on Apify](https://apify.com/abotapi/tesco-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~tesco-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["milk"], "market": "GB", "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "maxReviews": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `market` | string | Market |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `dietaries` | array | Lifestyle and dietary |
| `onlyNew` | boolean | New products only |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `minRating` | number | Minimum rating |
| `onlyOffers` | boolean | Offers only |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Fetch product details |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `maxReviews` | integer | Max reviews per product |
| `proxy` | object | Proxy configuration |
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

Full details on the [scraper page](https://apify.com/abotapi/tesco-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `id` | string |
| `tpnc` | string |
| `tpnb` | string |
| `baseProductId` | string |
| `gtin` | string |
| `title` | string |
| `brandName` | string |
| `description` | string |
| `status` | string |
| `isForSale` | boolean |
| `isNew` | boolean |
| `price` | float |
| `unitPrice` | float |
| `unitOfMeasure` | string |
| `currency` | string |
| `promotions` | list |
| `promotionText` | string |
| `clubcardPrice` | float |
| `isClubcardPrice` | boolean |
| `bulkBuyLimit` | integer |
| `bulkBuyLimitMessage` | string |
| `averageWeight` | integer |
| `productType` | string |
| `seller` | null |
| `restrictions` | list |
| `unavailabilityReasons` | list |
| `imageUrl` | string |
| `images` | list |
| `videos` | list |
| `superDepartmentName` | string |
| `departmentName` | string |
| `aisleName` | string |
| `shelfName` | string |
| `url` | string |
| `region` | string |
| `reviewCount` | integer |
| `overallRating` | float |
| `reviews` | list |
| `listingTotal` | integer |

---

[← All scrapers](../../README.md)
