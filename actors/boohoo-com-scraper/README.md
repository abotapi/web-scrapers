# boohoo Scraper

Scrape boohoo fashion products by keyword, category or URL. Extract product names, current and original prices, available sizes, size-level stock, full image galleries, delivery options and returns information. Ideal for fashion price monitoring and competitor research.

**[Open boohoo Scraper on Apify](https://apify.com/abotapi/boohoo-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~boohoo-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["dress"], "categories": ["womens-dresses"], "market": "uk", "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search terms |
| `categories` | array | Categories to browse (slugs) |
| `market` | string | Storefront |
| `sortBy` | string | Sort results by |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `onSaleOnly` | boolean | Only sale items |
| `inStockOnly` | boolean | Only in-stock items |
| `nextDayOnly` | boolean | Only next day delivery |
| `brands` | array | Brands |
| `sizes` | array | Sizes |
| `colours` | array | Colours |
| `classifications` | array | Ranges |
| `urls` | array | boohoo URLs |
| `fetchDetails` | boolean | Fetch full product details |
| `maxPages` | integer | Max pages per source |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `changeScope` | string | Change scope (incremental mode only) |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Expire after missed scans (incremental |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/boohoo-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `productKey` | string |
| `sku` | string |
| `name` | string |
| `slug` | string |
| `url` | string |
| `brand` | string |
| `description` | string |
| `productType` | string |
| `collection` | string |
| `classification` | string |
| `department` | string |
| `gender` | string |
| `categoryTaxonomy` | string |
| `styleTaxonomy` | string |
| `categorySlugs` | list |
| `categoryNames` | list |
| `breadcrumbs` | list |
| `occasion` | list |
| `neckLine` | string |
| `sleeveLength` | string |
| `length` | string |
| `design` | list |
| `detail` | list |
| `detailsAndCare` | string |
| `fabrication` | string |
| `season` | string |
| `publicationDate` | string |
| `isNew` | boolean |
| `isNextDay` | boolean |
| `isMarkdown` | boolean |
| `isGift` | boolean |
| `giftWithPurchase` | boolean |
| `badges` | list |
| `derivedFeatures` | list |
| `colour` | string |
| `colourFacet` | string |
| `colourVariants` | list |
| `size` | string |
| `sizes` | list |

---

[← All scrapers](../../README.md)
