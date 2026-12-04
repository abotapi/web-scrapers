# Gmarket.co.kr Scraper

Scrape Gmarket.co.kr product listings and customer reviews into clean JSON. Search by keyword, paste product URLs, or use review-only mode with a product ID. Fast, simple, and built for structured ecommerce data collection.

**[Open Gmarket.co.kr Scraper on Apify](https://apify.com/abotapi/gmarket-global-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~gmarket-global-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "keywords": ["laptop"], "sortBy": "GLOBAL_RANKPOINT", "maxReviewsPerProduct": 10, "maxPages": 1, "maxListings": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all", "maxItems": 10}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `keywords` | array | Keywords |
| `minPrice` | integer | Minimum price (KRW) |
| `maxPrice` | integer | Maximum price (KRW) |
| `overseaDeliveryOnly` | boolean | Oversea delivery only |
| `bigSmileOnly` | boolean | BigSmile promotion only |
| `sortBy` | string | Sort by |
| `urls` | array | URLs |
| `reviewsOnly` | boolean | Reviews only |
| `maxReviewsPerProduct` | integer | Max reviews per product |
| `maxPages` | integer | Max pages per search |
| `maxListings` | integer | Max total records |
| `fetchDetails` | boolean | Fetch detail pages (richer default) |
| `proxy` | object | Proxy |
| `expireAfterMissedScans` | integer | Grace scans before EXPIRED (incrementa |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `query` | string | Query (alias of keywords) |
| `startUrls` | array | Start URLs (alias of urls) |
| `maxItems` | integer | Max items (alias of maxListings) |
| `proxyConfiguration` | object | Proxy configuration (alias of proxy) |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/gmarket-global-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `product_id` | string |
| `product_url` | string |
| `price_krw` | integer |
| `original_price_krw` | integer |
| `coupon_price_krw` | null |
| `discount_amount_krw` | integer |
| `price_usd` | float |
| `discount_percent` | integer |
| `is_free_shipping` | boolean |
| `is_sponsored` | boolean |
| `is_oversea_delivery` | boolean |
| `is_big_smile` | boolean |
| `is_adult` | boolean |
| `seller_id` | null |
| `shop_handle` | string |
| `category_code_l` | string |
| `category_code_m` | string |
| `category_code_s` | string |
| `images_count` | integer |
| `images` | list |
| `image_url` | string |
| `scraped_at` | string |
| `goodsCode` | string |
| `title` | string |
| `linkUrl` | string |
| `imageUrl` | string |
| `additionalImages` | list |
| `sellPriceKrw` | integer |
| `originalPriceKrw` | string |
| `salePriceKrw` | string |
| `currencyPrice` | string |
| `discountRate` | string |
| `wasPriceKrw` | integer |
| `currentPriceKrw` | integer |
| `savingsAmountKrw` | null |
| `discountRatePercent` | integer |
| `isOnSpecial` | boolean |
| `isBigSmilePromo` | boolean |
| `bigSmileImageUrl` | null |
| `isSponsored` | boolean |

---

[← All scrapers](../../README.md)
