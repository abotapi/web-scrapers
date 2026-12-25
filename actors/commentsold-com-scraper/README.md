# CommentSold Scraper

Scrape CommentSold boutique shops by name or URL. Extract product catalogs, descriptions, variant prices, stock availability and product details. Collect live shopping status, show replays and shoppable videos. Supports scraping single or multiple shops.

**[Open CommentSold Scraper on Apify](https://apify.com/abotapi/commentsold-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~commentsold-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "shops": ["shopthemasonjar"], "collections": ["all-items"], "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `shops` | array | Shop names or shop links |
| `urls` | array | Shop links |
| `collections` | array | Collections |
| `searchQuery` | string | Keyword |
| `inStockOnly` | boolean | In-stock products only |
| `fetchDetails` | boolean | Read each product's full detail page |
| `includeLive` | boolean | Include the live surface |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `maxItems` | integer | Max results |
| `maxPages` | integer | Max pages per shop or link |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip results already delivered by earl |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/commentsold-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `shopSlug` | string |
| `shopUrl` | string |
| `productId` | string |
| `name` | string |
| `slug` | string |
| `brand` | string |
| `sku` | string |
| `brandSku` | null |
| `badge` | string |
| `taxCode` | string |
| `description` | string |
| `appDescription` | string |
| `priceMin` | integer |
| `priceMax` | integer |
| `currency` | string |
| `inStock` | boolean |
| `totalStock` | integer |
| `variantCount` | integer |
| `variants` | list |
| `imageUrl` | string |
| `imageUrls` | list |
| `videoUrl` | null |
| `publishedAt` | string |
| `isFreeGift` | boolean |
| `detailCollections` | list |
| `relatedProductIds` | list |
| `sizingGuide` | null |
| `subscriptionOptions` | list |
| `dropshipProductId` | null |
| `pdpDisplayOption` | null |
| `featuredPopClip` | null |
| `productType` | null |
| `videoSource` | null |
| `splitColor` | null |
| `splitSize` | null |
| `collectionKey` | string |
| `url` | string |
| `searchMode` | string |
| `searchQuery` | string |

---

[← All scrapers](../../README.md)
