# Ounass Scraper

Scrape Ounass (ounass.ae) luxury fashion across UAE, Saudi Arabia, Kuwait, Qatar, Bahrain and Oman in English or Arabic. Extract designers, prices, discounts, size-level stock, colours, categories, images, descriptions and size guides. Search by keyword, category or URL.

**[Open Ounass Scraper on Apify](https://apify.com/abotapi/ounass-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~ounass-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["prada bag"], "department": "women", "categories": ["women/bags"], "market": "AE", "language": "en", "sortBy": "popularity", "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `department` | string | Department |
| `categories` | array | Category paths |
| `urls` | array | Links to read |
| `market` | string | Market |
| `language` | string | Language |
| `sortBy` | string | Sort by |
| `designers` | array | Designers |
| `onSaleOnly` | boolean | Sale items only |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `fetchDetails` | boolean | Fetch product details |
| `maxItemsPerSearch` | integer | Max items per keyword, category or lin |
| `maxItems` | integer | Max items |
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

Full details on the [scraper page](https://apify.com/abotapi/ounass-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `productId` | string |
| `parentSku` | string |
| `sku` | string |
| `name` | string |
| `nameEnglish` | string |
| `brand` | string |
| `brandEnglish` | string |
| `url` | string |
| `market` | string |
| `language` | string |
| `currency` | string |
| `price` | integer |
| `originalPrice` | null |
| `discountPercent` | null |
| `isOnSale` | boolean |
| `inStock` | boolean |
| `availableSizes` | list |
| `totalStock` | integer |
| `variantCount` | integer |
| `variants` | list |
| `sizeType` | string |
| `color` | string |
| `colors` | list |
| `categoryPath` | string |
| `division` | string |
| `group` | string |
| `department` | string |
| `productClass` | string |
| `subClass` | string |
| `productType` | string |
| `gender` | string |
| `season` | string |
| `badges` | list |
| `twoHourDelivery` | boolean |
| `isExclusive` | boolean |
| `isClearance` | boolean |
| `isPromotion` | boolean |
| `wishlistCount` | integer |
| `image` | string |

---

[← All scrapers](../../README.md)
