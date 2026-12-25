# Ally Scraper

Scrape Australian fashion products from Showpo, UNIQLO, Glassons, Cotton On, Perfect Stranger, Ally Fashion and Country Road. Extract AUD prices, discounts, sizes, stock, images, variants and available reviews. Search all seven brands or paste URLs. Monitor catalogue changes on a schedule.

**[Open Ally Scraper on Apify](https://apify.com/abotapi/showpo-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~showpo-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "retailers": ["showpo", "uniqlo", "glassons", "cottonon", "perfectstranger", "allyfashion", "countryroad"], "market": "AU", "searchTerms": ["dress"], "collections": ["dresses"], "maxReviews": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `retailers` | array | Retailers (search mode) |
| `market` | string | Market |
| `searchTerms` | array | Keywords |
| `collections` | array | Collections |
| `urls` | array | Retailer links (any mix) |
| `fetchDetails` | boolean | Fetch product details |
| `maxReviews` | integer | Max reviews per product |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per source |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip listings delivered by earlier run |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/showpo-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `productId` | string |
| `title` | string |
| `url` | string |
| `brand` | string |
| `price` | float |
| `currency` | string |
| `compareAtPrice` | null |
| `variants` | list |
| `images` | list |
| `imageDetails` | list |
| `handle` | string |
| `options` | list |
| `description` | string |
| `productType` | string |
| `tags` | list |
| `recordId` | string |
| `retailer` | string |
| `market` | string |
| `scrapedAt` | string |
| `reviewsCount` | null |
| `imageUrls` | list |
| `listPrice` | null |
| `availableForSale` | boolean |
| `sizesAvailable` | list |
| `reviews` | list |
| `reviewsCountLoaded` | integer |

---

[← All scrapers](../../README.md)
