# Argos Scraper

Scrape Argos (argos.co.uk) products: prices, was-prices and offers, delivery costs, EAN, images, categories, ratings and customer reviews. Search by keyword or paste search, category, brand, product and sitemap links, with brand, price, rating and offer filters.

**[Open Argos Scraper on Apify](https://apify.com/abotapi/argos-co-uk-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~argos-co-uk-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["kettle"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "maxReviews": 10, "maxReviewsPerProduct": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "GB"}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `minRating` | number | Minimum rating |
| `onlyOffers` | boolean | Offers only |
| `onlyOnSale` | boolean | Only on sale |
| `urls` | array | Links to read |
| `categoryUrls` | array | Category links |
| `productUrls` | array | Product links |
| `includeSubcategories` | boolean | Include subcategories |
| `fetchDetails` | boolean | Fetch product details |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `maxReviews` | integer | Max reviews per product |
| `maxProductsPerSource` | integer | Max products per source |
| `includeDetails` | boolean | Include product details |
| `includeReviews` | boolean | Include reviews |
| `maxReviewsPerProduct` | integer | Max reviews per product (alias) |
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

Full details on the [scraper page](https://apify.com/abotapi/argos-co-uk-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `productId` | string |
| `name` | string |
| `brand` | string |
| `price` | integer |
| `wasPrice` | null |
| `currency` | string |
| `discountPercent` | null |
| `specialOfferText` | null |
| `avgRating` | float |
| `reviewsCount` | integer |
| `deliveryCost` | float |
| `freeDelivery` | boolean |
| `deliverable` | boolean |
| `collectable` | boolean |
| `reservable` | boolean |
| `fulfilmentAgent` | string |
| `clearance` | boolean |
| `hasVariations` | boolean |
| `hasMultiplePrices` | boolean |
| `soldByTrustedSeller` | boolean |
| `madeToOrder` | boolean |
| `badge` | object |
| `creditAttributes` | object |
| `relevancyRank` | integer |
| `image` | string |
| `images` | list |
| `url` | string |
| `category` | string |
| `breadcrumb` | list |
| `description` | string |
| `ean` | string |
| `channels` | list |
| `maximumQuantity` | integer |
| `ageRestrictedFlag` | boolean |
| `fastTrack` | boolean |
| `variants` | null |
| `inStock` | boolean |
| `globallyOutOfStock` | boolean |
| `endOfLineOutOfStock` | boolean |

---

[← All scrapers](../../README.md)
