# Kaufland.de Scraper

Scrape Kaufland.de, Germany's hypermarket and online marketplace: keyword/category/brand search or paste links. Current price, UVP was-price and discount on Angebote deals, grocery unit price, brand, breadcrumb path, EAN, marketplace seller, variant matrix, per-category specs, and native reviews.

**[Open Kaufland.de Scraper on Apify](https://apify.com/abotapi/kaufland-de-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~kaufland-de-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerm": "kaffee", "sortBy": "natural", "maxReviewsPerProduct": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "DE"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerm` | string | Search keyword |
| `category` | string | Category ID (optional) |
| `brand` | string | Brand / manufacturer (optional) |
| `specialsOnly` | boolean | Specials only (Angebote / deals) |
| `minPrice` | integer | Minimum price (EUR) |
| `maxPrice` | integer | Maximum price (EUR) |
| `sortBy` | string | Sort order |
| `includeSponsored` | boolean | Include sponsored products |
| `urls` | array | URLs to scrape |
| `fetchDetails` | boolean | Fetch full product detail |
| `fetchReviews` | boolean | Fetch reviews |
| `maxReviewsPerProduct` | integer | Max reviews per product |
| `keywordReviews` | string | Review keyword filter |
| `fetchOffers` | boolean | Fetch competing offers |
| `maxOffersPerProduct` | integer | Max offers per product |
| `fetchSellerDetails` | boolean | Fetch seller details |
| `maxPages` | integer | Max pages per search |
| `maxItems` | integer | Max products total |
| `proxy` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/kaufland-de-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `productId` | string |
| `title` | string |
| `url` | string |
| `image` | string |
| `price` | float |
| `currency` | string |
| `originalPrice` | null |
| `discountAmount` | null |
| `discountPercent` | null |
| `isOnSpecial` | boolean |
| `unitPrice` | object |
| `promoLabel` | string |
| `seller` | string |
| `rating` | float |
| `reviewCount` | integer |
| `priceText` | string |
| `sponsored` | boolean |
| `bestPrice` | boolean |
| `ean` | string |
| `brand` | string |
| `categoryId` | integer |
| `categoryTitle` | string |
| `images` | list |
| `sellerId` | string |
| `shippingCost` | integer |
| `deliveryEstimate` | object |
| `inStock` | boolean |
| `condition` | string |
| `badges` | list |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
