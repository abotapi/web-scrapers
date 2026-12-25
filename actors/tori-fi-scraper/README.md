# Tori.fi Scraper

Scrape Tori.fi, Finland's classifieds marketplace, by keyword, filters or URL. Extract listing titles, prices, photos, categories, item conditions, locations and seller details. Supports individual listings, shops and search URLs for market research and price comparison.

**[Open Tori.fi Scraper on Apify](https://apify.com/abotapi/tori-fi-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~tori-fi-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["polkupyora"], "sortBy": "RELEVANCE", "sellerType": "any", "tradeType": "any", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | What do you want to scrape |
| `searchTerms` | array | Search keywords |
| `categories` | array | Categories |
| `productCategory` | string | Sub category code |
| `brandId` | string | Brand code |
| `sortBy` | string | Sort by |
| `minPrice` | integer | Minimum price (EUR) |
| `maxPrice` | integer | Maximum price (EUR) |
| `postedAfter` | string | Posted after |
| `postedBefore` | string | Posted before |
| `conditions` | array | Condition |
| `sellerType` | string | Seller type |
| `tradeType` | string | Listing type |
| `regions` | array | Regions |
| `publishedToday` | boolean | Published today only |
| `deliveryOnly` | boolean | Delivery offered only |
| `latitude` | number | Latitude |
| `longitude` | number | Longitude |
| `radiusMeters` | integer | Radius (meters) |
| `urls` | array | Tori links |
| `listingIds` | array | Listing IDs |
| `fetchDetails` | boolean | Add listing details |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy |
| `excludeAlreadyDelivered` | boolean | Skip listings returned by earlier runs |
| `baselineDatasetId` | string | Start from an existing dataset (increm |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact update rows (incremental mode  |
| `expireAfterMissedScans` | integer | Expire after N missed full scans (incr |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/tori-fi-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `adId` | string |
| `id` | string |
| `url` | string |
| `canonicalUrl` | string |
| `title` | string |
| `description` | string |
| `price` | integer |
| `currency` | string |
| `tradeType` | string |
| `adType` | integer |
| `flags` | list |
| `labels` | list |
| `sellerType` | string |
| `condition` | null |
| `organisationName` | string |
| `brand` | null |
| `location` | string |
| `postalCode` | string |
| `postalName` | string |
| `lat` | float |
| `lng` | float |
| `coordinateAccuracy` | integer |
| `publishedAt` | string |
| `editedAt` | string |
| `imageUrl` | string |
| `imageUrls` | list |
| `images` | list |
| `categoryId` | integer |
| `categoryPath` | list |
| `attributes` | null |
| `isInactive` | boolean |
| `buyNow` | boolean |
| `sellerPaysShipping` | boolean |
| `eligibleForShipping` | boolean |
| `isWebstore` | boolean |
| `ownerId` | integer |
| `availability` | string |
| `shop` | object |
| `matchCount` | integer |

---

[← All scrapers](../../README.md)
