# HomePro Thailand Scraper

Scrape HomePro (homepro.co.th) appliances, furniture, tools, garden and pet products by keyword, category, brand or URL. Extract product names, prices, net and final prices, original prices, discounts, stock availability, image galleries, specifications and warranty details.

**[Open HomePro Thailand Scraper on Apify](https://apify.com/abotapi-labs/homepro-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~homepro-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["tcl"], "categories": ["APP01"], "sortBy": "popularity", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search terms |
| `categories` | array | Category codes |
| `brands` | array | Brands |
| `minPrice` | number | Minimum price (THB) |
| `maxPrice` | number | Maximum price (THB) |
| `inStockOnly` | boolean | In stock only |
| `sortBy` | string | Sort results by |
| `urls` | array | HomePro links |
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

Full details on the [scraper page](https://apify.com/abotapi-labs/homepro-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `sku` | string |
| `url` | string |
| `name` | string |
| `nameEn` | string |
| `brand` | string |
| `seller` | string |
| `sellerId` | string |
| `price` | integer |
| `netPrice` | integer |
| `finalPrice` | float |
| `originalPrice` | integer |
| `discount` | integer |
| `discountPercent` | integer |
| `isNetPrice` | boolean |
| `currency` | string |
| `availability` | string |
| `stockQty` | integer |
| `categories` | list |
| `categoryCodes` | list |
| `mchId` | string |
| `image` | string |
| `images` | list |
| `description` | string |
| `features` | list |
| `specifications` | list |
| `warranty` | list |
| `promotionTags` | list |
| `deliveryOptions` | list |
| `soldCount` | integer |
| `searchKeyword` | string |
| `searchRank` | integer |
| `searchPage` | integer |
| `searchTotalItems` | integer |
| `sourceCategory` | null |
| `detailFetched` | boolean |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
