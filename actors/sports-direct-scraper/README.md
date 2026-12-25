# Sports Direct UK Scraper

Scrape Sports Direct (sportsdirect.com) UK products by keyword, filters or URL. Extract prices, original prices, discounts, brands, sizes, size-level stock, colours, ratings, images and product attributes. Supports category, brand, sale and product URLs.

**[Open Sports Direct UK Scraper on Apify](https://apify.com/abotapi/sports-direct-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~sports-direct-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["nike air max"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "maxResults": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `genders` | array | Gender or age group |
| `categories` | array | Product types |
| `colours` | array | Colours |
| `sizes` | array | Sizes |
| `minPrice` | number | Minimum price (GBP) |
| `maxPrice` | number | Maximum price (GBP) |
| `minDiscount` | integer | Minimum discount (%) |
| `minRating` | number | Minimum rating |
| `onSaleOnly` | boolean | Products on sale only |
| `inStockOnly` | boolean | In-stock products only |
| `urls` | array | Links to read |
| `categoryUrls` | array | Category links (alias of Links to read |
| `fetchDetails` | boolean | Fetch product details |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxResults` | integer | Max results (alias of Max items) |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Missed scans before EXPIRED (increment |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `chatBotToken` | string | Chat-bot token |
| `chatBotChatId` | string | Chat-bot chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/sports-direct-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `objectID` | string |
| `colourCode` | string |
| `styleCode` | string |
| `name` | string |
| `cleanproductname` | string |
| `brand` | string |
| `webbrand` | string |
| `description` | string |
| `features` | list |
| `colourName` | string |
| `cleancolour` | string |
| `genderage` | string |
| `webgender` | string |
| `category` | string |
| `webcategory` | string |
| `webcat` | string |
| `subcategory` | string |
| `subcategorygroup` | string |
| `activity` | string |
| `activitygroup` | string |
| `webstyle` | string |
| `sellingPrice` | integer |
| `ticketPrice` | float |
| `discountValue` | float |
| `discountPercentage` | float |
| `frasersPlusPrice` | integer |
| `currency` | string |
| `imageSash` | string |
| `discountsash` | string |
| `textSashes` | list |
| `productLink` | string |
| `url` | string |
| `imageUrl` | string |
| `alternativeImages` | list |
| `cleansize` | list |
| `sizeVariants` | list |
| `hasInventory` | boolean |
| `inStock` | boolean |
| `availableQuantity` | integer |

---

[← All scrapers](../../README.md)
