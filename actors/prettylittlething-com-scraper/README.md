# PrettyLittleThing Scraper

Scrape PrettyLittleThing (prettylittlething.com) and its brand collections such as boohoo, NastyGal, MissPap, Coast and Wallis: price, was price, sizes in stock, colours, full image gallery, category path and care details. Search, browse categories or paste links, on five storefronts.

**[Open PrettyLittleThing Scraper on Apify](https://apify.com/abotapi-labs/prettylittlething-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~prettylittlething-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["maxi dress"], "market": "uk", "sortBy": "relevance", "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search terms |
| `categories` | array | Categories (slugs) |
| `market` | string | Storefront market |
| `collections` | array | Brand collections |
| `sortBy` | string | Sort results by |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `onSaleOnly` | boolean | Only sale items |
| `inStockOnly` | boolean | Only in-stock items |
| `urls` | array | PrettyLittleThing links |
| `fetchDetails` | boolean | Fetch product page details |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per source |
| `proxy` | object | Proxy configuration |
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

Full details on the [scraper page](https://apify.com/abotapi-labs/prettylittlething-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `objectID` | string |
| `productKey` | string |
| `slug` | string |
| `url` | string |
| `name` | string |
| `description` | string |
| `descriptionText` | string |
| `brand` | string |
| `collection` | string |
| `department` | string |
| `classification` | string |
| `categoryTaxonomy` | string |
| `styleTaxonomy` | string |
| `productType` | string |
| `gender` | string |
| `season` | string |
| `occasion` | list |
| `length` | string |
| `sleeveLength` | string |
| `fabrication` | string |
| `design` | null |
| `detail` | null |
| `detailsAndCare` | string |
| `breadcrumbs` | list |
| `categoryNames` | list |
| `categorySlugs` | list |
| `price` | integer |
| `wasPrice` | integer |
| `discountPercentage` | integer |
| `discountBands` | list |
| `priceBands` | list |
| `hasTalonDiscount` | boolean |
| `currency` | string |
| `market` | string |
| `priceVariants` | list |
| `pricesBySize` | list |
| `sizeOffers` | list |
| `isOnStock` | boolean |
| `availableQuantity` | integer |
| `sizes` | list |

---

[← All scrapers](../../README.md)
