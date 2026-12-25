# Sydney Tools & Total Tools Scraper

Scrape Sydney Tools (sydneytools.com.au) and Total Tools (totaltools.com.au) power tools, hand tools and workshop products by keyword, category, brand or URL. Get prices, discounts, stock, specifications, image galleries, variants, customer reviews and store details.

**[Open Sydney Tools & Total Tools Scraper on Apify](https://apify.com/abotapi/sydney-tools-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~sydney-tools-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "sites": ["sydneytools"], "searchTerms": ["drill"], "sortBy": "featured", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `sites` | array | Stores to scrape |
| `searchTerms` | array | Search terms |
| `categories` | array | Categories or brand pages |
| `minPrice` | number | Minimum price (AUD) |
| `maxPrice` | number | Maximum price (AUD) |
| `sortBy` | string | Sort results by |
| `brands` | array | Brands |
| `urls` | array | Store links |
| `storeStates` | array | Branch states |
| `fetchDetails` | boolean | Fetch full product details |
| `maxReviews` | integer | Reviews per product |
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

Full details on the [scraper page](https://apify.com/abotapi/sydney-tools-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `id` | string |
| `site` | string |
| `sku` | string |
| `model` | string |
| `secondModel` | null |
| `name` | string |
| `urlSlug` | string |
| `fullUrl` | string |
| `brand` | object |
| `currency` | string |
| `price` | integer |
| `regularPrice` | integer |
| `priceDropPercent` | null |
| `discount` | null |
| `priceRange` | object |
| `tierPrices` | null |
| `clearance` | boolean |
| `callForPrice` | boolean |
| `priceMatch` | boolean |
| `inStoreOnly` | boolean |
| `specialOrder` | null |
| `nonStock` | boolean |
| `limitedStock` | boolean |
| `freeShippingEligible` | boolean |
| `bulkyGood` | null |
| `status` | string |
| `type` | string |
| `quantity` | null |
| `stockAvailable` | null |
| `deliveryTimeLabel` | string |
| `shipOn` | null |
| `metaDescription` | string |
| `attributes` | null |
| `voltage` | null |
| `product_type` | null |
| `mainImage` | string |
| `labels` | null |
| `description` | string |
| `specification` | null |

---

[← All scrapers](../../README.md)
