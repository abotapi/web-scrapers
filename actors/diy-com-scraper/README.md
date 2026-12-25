# B&Q UK Scraper

Scrape B&Q (diy.com) products by keyword or URL. Extract prices, VAT, discounts, EANs, descriptions, specifications, images, ratings, delivery and click & collect availability. Includes store-level stock, aisle and bay locations. Supports category, search, brand and product URLs.

**[Open B&Q UK Scraper on Apify](https://apify.com/abotapi/diy-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~diy-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["hammer"], "sortBy": "relevance", "soldBy": "any", "storeId": "1292", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "GB"}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `soldBy` | string | Sold by |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `minRating` | number | Minimum rating |
| `onlyOffers` | boolean | Offers only |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Fetch in-store stock |
| `storeId` | string | Store ID |
| `postalCode` | string | Postcode area (optional) |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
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
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/diy-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `ean` | string |
| `sku` | string |
| `seoId` | string |
| `name` | string |
| `shortName` | string |
| `brand` | string |
| `description` | string |
| `features` | list |
| `infoBullets` | list |
| `specifications` | list |
| `price` | float |
| `priceExVat` | float |
| `originalPrice` | null |
| `saving` | null |
| `savingExVat` | null |
| `discountPercentage` | null |
| `currency` | string |
| `vatRate` | integer |
| `unitOfMeasure` | string |
| `rating` | integer |
| `reviewCount` | integer |
| `image` | string |
| `images` | list |
| `url` | string |
| `category` | string |
| `categoryId` | string |
| `categories` | list |
| `categoryIds` | list |
| `breadcrumbs` | list |
| `sellerName` | string |
| `sellerId` | null |
| `offerId` | null |
| `isMarketplace` | boolean |
| `productStatus` | string |
| `purchasable` | boolean |
| `promotions` | list |
| `merchandisingTags` | list |
| `multiSku` | boolean |
| `multiSkuVariants` | list |

---

[← All scrapers](../../README.md)
