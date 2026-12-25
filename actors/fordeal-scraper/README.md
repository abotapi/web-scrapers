# Fordeal Scraper

Scrape Fordeal (fordeal.com) products across Saudi Arabia, the UAE, Kuwait, Qatar, Bahrain, Oman, Egypt and more in English or Arabic: prices, discounts, stock per SKU, gallery, specifications, size charts, delivery terms and customer reviews. Search by keyword, pick categories or paste links.

**[Open Fordeal Scraper on Apify](https://apify.com/abotapi/fordeal-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~fordeal-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["dress"], "categories": ["130000036"], "region": "SA", "language": "en", "sortBy": "recommended", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `categories` | array | Categories |
| `urls` | array | Links to read |
| `region` | string | Market |
| `language` | string | Language |
| `sortBy` | string | Sort by |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `inStockOnly` | boolean | In stock only |
| `discountedOnly` | boolean | Discounted only |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch reviews |
| `maxReviews` | integer | Max reviews per product |
| `maxPages` | integer | Max pages per keyword or category |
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

Full details on the [scraper page](https://apify.com/abotapi/fordeal-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `id` | integer |
| `title` | string |
| `url` | string |
| `region` | string |
| `language` | string |
| `cur` | string |
| `price` | float |
| `originalPrice` | float |
| `display_discount_price_text` | string |
| `display_discount_price_nocur_text` | string |
| `display_original_price_text` | string |
| `realOriginalPrice` | string |
| `discount` | integer |
| `isDiscount` | boolean |
| `discountTimerSeconds` | integer |
| `inStock` | boolean |
| `status` | integer |
| `sellNum` | integer |
| `sevenDaySales` | integer |
| `orderNumber` | integer |
| `likeNum` | integer |
| `shopId` | integer |
| `catPath` | list |
| `newCatId` | integer |
| `category_name` | null |
| `categoryId` | null |
| `categoryPath` | null |
| `display_image` | string |
| `imageUrls` | list |
| `images` | object |
| `videoUrl` | null |
| `detail` | list |
| `specifications` | list |
| `skus` | list |
| `skuAttrs` | list |
| `sizeChartDTO` | object |
| `freeReturn` | object |
| `shipExpectTime` | string |
| `regionCanSale` | boolean |

---

[← All scrapers](../../README.md)
