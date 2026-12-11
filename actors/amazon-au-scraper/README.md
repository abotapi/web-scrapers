# Amazon Australia Product & Reviews Scraper

Scrape Amazon Australia (amazon.com.au) products and customer reviews. Search by keyword or paste product, search and category URLs. Returns title, brand, price, list price, rating, review count, star distribution, availability, features, images, categories, specs, best-seller rank and seller.

**[Open Amazon Australia Product & Reviews Scraper on Apify](https://apify.com/abotapi/amazon-au-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~amazon-au-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "queries": ["echo dot"], "sortBy": "relevance", "minRating": "0", "maxReviewsPerProduct": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "AU"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `queries` | array | Search keywords |
| `sortBy` | string | Sort by |
| `specialsOnly` | boolean | Deals & discounts only |
| `urls` | array | Amazon Australia URLs / ASINs |
| `minRating` | string | Minimum average rating |
| `minPrice` | integer | Minimum price (AUD) |
| `maxPrice` | integer | Maximum price (AUD) |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch customer reviews |
| `maxReviewsPerProduct` | integer | Max reviews per product |
| `maxProductVariantsAsSeparateResults` | integer | Variants as separate results |
| `maxItems` | integer | Max products |
| `maxPages` | integer | Max pages per search |
| `proxy` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/amazon-au-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `asin` | string |
| `title` | string |
| `url` | string |
| `brand` | string |
| `price` | integer |
| `listPrice` | integer |
| `currency` | string |
| `rating` | float |
| `reviewsCount` | integer |
| `ratingDistribution` | object |
| `availability` | null |
| `inStock` | null |
| `features` | list |
| `description` | null |
| `categories` | null |
| `specs` | null |
| `bestSellersRank` | null |
| `answeredQuestions` | null |
| `deliveryDate` | string |
| `variants` | list |
| `variantDimensions` | list |
| `seller` | string |
| `shipsFrom` | null |
| `images` | list |
| `thumbnailImage` | string |
| `sponsored` | boolean |
| `promoLabel` | null |
| `searchMode` | string |
| `originalAsin` | string |
| `loadedCountryCode` | string |
| `locationText` | string |
| `visitStoreLink` | string |
| `delivery` | string |
| `shippingPrice` | string |
| `returnPolicy` | string |
| `variantAttributes` | object |
| `galleryThumbnails` | list |
| `stars` | float |
| `starsBreakdown` | object |
| `highResolutionImages` | list |

---

[← All scrapers](../../README.md)
