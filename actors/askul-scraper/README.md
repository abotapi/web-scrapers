# ASKUL Scraper

Scrape ASKUL (askul.co.jp) office supplies and workplace goods in Japan: prices with and without tax, stock, delivery dates, brand, maker, JAN code, picture gallery, specifications, ratings and category paths. Search by keyword or category, or paste search, category, product and series links.

**[Open ASKUL Scraper on Apify](https://apify.com/abotapi/askul-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~askul-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["コピー用紙"], "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `category` | string | Category code |
| `minPrice` | integer | Minimum price (JPY, tax included) |
| `maxPrice` | integer | Maximum price (JPY, tax included) |
| `minRating` | number | Minimum rating |
| `excludeSponsored` | boolean | Leave out sponsored placements |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Read every product page |
| `includeSeriesVariants` | boolean | Expand variation groups |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `proxy` | object | Proxy configuration |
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

Full details on the [scraper page](https://apify.com/abotapi/askul-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `productCode` | string |
| `url` | string |
| `title` | string |
| `brand` | string |
| `maker` | string |
| `jan` | string |
| `imageUrl` | string |
| `images` | list |
| `priceTaxIncl` | integer |
| `priceTaxExcl` | integer |
| `unitPrice` | float |
| `unitPriceLabel` | string |
| `currency` | string |
| `salesUnit` | string |
| `ratingValue` | integer |
| `ratingCount` | integer |
| `purchaseCountText` | string |
| `stockStatus` | string |
| `availability` | string |
| `deliveryEstimate` | string |
| `deliveryOptions` | list |
| `environmentScore` | integer |
| `description` | string |
| `specTable` | object |
| `breadcrumb` | list |
| `categoryCodes` | list |
| `categoryName` | string |
| `categoryItemCount` | integer |
| `seriesUrl` | string |
| `variationAxes` | list |
| `variationCount` | integer |
| `badges` | list |
| `isSponsored` | boolean |
| `position` | integer |
| `query` | string |
| `sourceUrl` | null |
| `detailFetched` | boolean |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
