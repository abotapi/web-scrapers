# Harvey Norman NZ Scraper

Scrape Harvey Norman New Zealand (harveynorman.co.nz) electronics, appliances and furniture by keyword or URL. Extract product names, NZD prices, discounts, stock availability and customer reviews. Supports product, category and search URLs for price comparison and market research.

**[Open Harvey Norman NZ Scraper on Apify](https://apify.com/abotapi-labs/harvey-norman-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~harvey-norman-nz-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "keywords": ["laptop"], "proxyConfiguration": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `keywords` | array | Search keywords |
| `minPrice` | number | Minimum price (NZD) |
| `maxPrice` | number | Maximum price (NZD) |
| `excludeSearchFallback` | boolean | Drop loosely-matched search rows |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Read product pages for details |
| `fetchReviews` | boolean | Collect customer reviews |
| `maxReviewsPerProduct` | number | Max reviews per product |
| `maxItems` | number | Max products per run |
| `maxPages` | number | Max pages per scope |
| `proxyConfiguration` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Exclude products delivered in previous |
| `notifyOnlyChanges` | boolean | Notify on changes only |
| `notificationLimit` | number | Notification rows limit |
| `slackWebhookUrl` | string | Slack webhook URL |
| `discordWebhookUrl` | string | Discord webhook URL |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi-labs/harvey-norman-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `productId` | string |
| `url` | string |
| `name` | string |
| `productCode` | string |
| `price` | integer |
| `imageUrl` | string |
| `imageUrls` | list |
| `quantity` | integer |
| `brand` | string |
| `attributes` | list |
| `description` | string |
| `inStock` | boolean |
| `categoryPath` | list |
| `detailFetched` | boolean |
| `reviewsFetched` | boolean |

---

[← All scrapers](../../README.md)
