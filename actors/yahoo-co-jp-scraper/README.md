# Yahoo Auctions Japan & Shopping Scraper

Scrape Yahoo Japan Auctions and Shopping by keyword or URL. Extract current and final prices, bids, watchers, shipping, condition, PayPay points, brands, stores, images, descriptions and seller ratings. Supports active and sold auctions, filters and API export.

**[Open Yahoo Auctions Japan & Shopping Scraper on Apify](https://apify.com/abotapi/yahoo-co-jp-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~yahoo-co-jp-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"vertical": "auctions", "mode": "search", "searchTerms": ["nintendo switch"], "auctionStatus": "open", "sortBy": "relevance", "listingFormat": "any", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `vertical` | string | Catalog (auctions or shopping) |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `auctionStatus` | string | Auctions to search |
| `sortBy` | string | Sort by |
| `minPrice` | integer | Minimum price (JPY) |
| `maxPrice` | integer | Maximum price (JPY) |
| `itemConditions` | array | Item conditions |
| `listingFormat` | string | Listing format |
| `freeShippingOnly` | boolean | Free shipping only |
| `newArrivalsOnly` | boolean | New arrivals only |
| `categoryIds` | array | Category IDs |
| `brandIds` | array | Brand IDs |
| `sellerIds` | array | Seller IDs |
| `sellerTypes` | array | Seller types |
| `prefectureCodes` | array | Prefecture codes |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Fetch auction details |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `excludeAlreadyDelivered` | boolean | Skip what earlier runs returned |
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

Full details on the [scraper page](https://apify.com/abotapi/yahoo-co-jp-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `auctionId` | string |
| `title` | string |
| `url` | string |
| `imageUrl` | string |
| `images` | list |
| `currency` | string |
| `price` | integer |
| `startPrice` | integer |
| `initPriceNoTax` | integer |
| `taxinPrice` | integer |
| `taxinStartPrice` | integer |
| `taxRate` | integer |
| `finalPrice` | null |
| `buyNowPrice` | integer |
| `buyNowPriceNoTax` | integer |
| `bidCount` | integer |
| `bidderCount` | integer |
| `watchCount` | integer |
| `quantity` | integer |
| `startTime` | string |
| `endTime` | string |
| `endTimeStatus` | string |
| `leftTime` | float |
| `status` | string |
| `itemCondition` | string |
| `conditionName` | string |
| `isFixedPrice` | boolean |
| `isFleamarketItem` | boolean |
| `isShoppingItem` | boolean |
| `isFreeShipping` | boolean |
| `hasShippingFee` | boolean |
| `currentPriceShippingFee` | null |
| `buyNowPriceShippingFee` | null |
| `chargeForShipping` | string |
| `shipping` | object |
| `isWorldwideDelivery` | boolean |
| `prefectureCode` | string |
| `categoryId` | integer |
| `categoryName` | string |
| `categoryPath` | list |

---

[← All scrapers](../../README.md)
