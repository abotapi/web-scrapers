# Boots UK Scraper

Scrape Boots (boots.com) products by keyword, category, brand or URL. Extract current and regular prices, discounts, unit prices, stock and basket availability, ratings, promotions, variants, categories and product attributes. Supports search, category and product URLs.

**[Open Boots UK Scraper on Apify](https://apify.com/abotapi/boots-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~boots-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["shampoo"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "GB"}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `categories` | array | Categories |
| `sortBy` | string | Sort by |
| `sort` | string | Sort (alternative name) |
| `brands` | array | Brands |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `minRating` | number | Minimum rating |
| `onlyOffers` | boolean | Offers only |
| `facetFilters` | object | Other filters |
| `urls` | array | Links to read |
| `url` | string | Single link (alternative) |
| `categoryUrl` | string | Single category link (alternative) |
| `itemSlug` | string | Single product address (alternative) |
| `itemId` | string | Single product address, named itemId ( |
| `productId` | string | Single product address, named productI |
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

Full details on the [scraper page](https://apify.com/abotapi/boots-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `objectId` | string |
| `partNumber` | string |
| `manufacturerModel` | string |
| `articleNumber` | string |
| `parentId` | string |
| `title` | string |
| `brand` | string |
| `url` | string |
| `currency` | string |
| `price_current` | integer |
| `price_regular` | integer |
| `price_saving` | integer |
| `price_per_unit` | string |
| `size` | string |
| `rating_average` | float |
| `rating_count` | integer |
| `in_stock` | boolean |
| `can_add_to_basket` | boolean |
| `stock_message` | string |
| `stock_message_text` | string |
| `express_delivery` | boolean |
| `promotions` | list |
| `promotionsByChannel` | object |
| `has_other_promotion` | boolean |
| `advantage_card_points` | integer |
| `opticians` | boolean |
| `image` | string |
| `images` | list |
| `variants` | list |
| `has_size_variants` | boolean |
| `categories` | list |
| `attributes` | object |
| `position` | integer |
| `page` | integer |
| `query` | string |
| `sourceUrl` | null |
| `totalResults` | integer |
| `scrapedAt` | string |
| `operation` | string |

---

[← All scrapers](../../README.md)
