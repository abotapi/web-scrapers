# The Warehouse NZ Scraper

Scrape The Warehouse NZ (thewarehouse.co.nz) products by keyword, category or URL. Extract prices, stock availability, brands, images, category paths, attributes and product details, with optional customer reviews. Supports sorting, pagination and MCP export.

**[Open The Warehouse NZ Scraper on Apify](https://apify.com/abotapi/thewarehouse-co-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~thewarehouse-co-nz-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "queries": ["toaster"], "sortBy": "relevance", "maxItems": 10, "maxPages": 1, "maxReviewsPerProduct": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "NZ"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `queries` | array | Search keywords |
| `specialsCategory` | string | Specials category |
| `sortBy` | string | Sort by |
| `urls` | array | The Warehouse URLs |
| `fetchDetails` | boolean | Fetch product details |
| `includeUnavailable` | boolean | Include unavailable products |
| `maxItems` | integer | Max products |
| `maxPages` | integer | Max pages per query / URL |
| `fetchReviews` | boolean | Fetch customer reviews |
| `maxReviewsPerProduct` | integer | Max reviews per product |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Exclude already delivered products |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/thewarehouse-co-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `url` | string |
| `productId` | string |
| `sku` | string |
| `gtin` | string |
| `mpn` | string |
| `title` | string |
| `brand` | string |
| `description` | string |
| `category` | string |
| `breadcrumbs` | list |
| `price` | float |
| `priceMax` | float |
| `priceText` | string |
| `currency` | string |
| `availability` | string |
| `condition` | null |
| `image` | string |
| `images` | list |
| `imageCount` | integer |
| `ratingValue` | float |
| `ratingCount` | null |
| `reviewCount` | null |
| `categoryPath` | list |
| `marketplaceProduct` | boolean |
| `sellerName` | null |
| `reviews` | null |
| `attributes` | object |
| `rawProduct` | object |
| `isOnSpecial` | boolean |
| `offerEndsAt` | null |
| `specialsCategory` | null |
| `features` | list |
| `wasPrice` | null |
| `promotionFlags` | null |
| `isClearance` | null |
| `inStock` | boolean |
| `sourceUrl` | string |
| `scrapedAt` | string |
| `name` | string |
| `imageUrl` | string |

---

[← All scrapers](../../README.md)
