# Costco AU Scraper

Scrape Costco.com.au products by keyword or product, search and category URLs. Extract prices, brands, ratings, review counts and text, stock, images, specifications, promotions and full product details in clean structured data.

**[Open Costco AU Scraper on Apify](https://apify.com/abotapi/costco-au-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~costco-au-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "market": "au", "queries": ["laptop"], "sortBy": "relevance", "minRating": "0", "maxReviewsPerProduct": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true}, "limit": 10}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `market` | string | Costco country |
| `queries` | array | Search keywords |
| `category` | string | Category (code or category link) |
| `specialsCategory` | string | Specials / offers |
| `brand` | string | Brand |
| `sortBy` | string | Sort by |
| `minRating` | string | Minimum average rating |
| `filters` | array | Facet filters |
| `rawQuery` | string | Raw query expression |
| `page` | integer | Start from results page |
| `urls` | array | Costco links or product codes (any cou |
| `listCategories` | boolean | List categories |
| `level` | integer | Category depth |
| `includeNonCos` | boolean | Include promotional collections |
| `minPrice` | integer | Minimum price (market currency, AUD fo |
| `maxPrice` | integer | Maximum price (market currency, AUD fo |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch customer reviews |
| `maxReviewsPerProduct` | integer | Max reviews per product |
| `maxItems` | integer | Max products |
| `maxPages` | integer | Max pages per search |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products already delivered by ear |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |
| `operation` | string | Old name of Mode |
| `query` | string | Old name of Search keywords |
| `limit` | integer | Old name of Max products |
| `sort` | string | Old name of Sort by |
| `details` | boolean | Old name of Fetch product details |
| `refresh` | boolean | Old option skip the delivered-products |
| `customProxyUrl` | string | Old name of Custom proxy URL |
| `proxyCountry` | string | Old name of Proxy country |
| `categoryCode` | string | Old name of Category (kept for saved i |
| `parentId` | string | Old name of Category, whole branch (ke |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/costco-au-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `code` | string |
| `name` | string |
| `title` | string |
| `englishName` | string |
| `url` | string |
| `brand` | string |
| `price` | float |
| `priceFormatted` | string |
| `currency` | string |
| `priceMin` | null |
| `priceMax` | null |
| `priceRange` | null |
| `priceHidden` | boolean |
| `membershipRequired` | boolean |
| `averageRating` | float |
| `numberOfReviews` | integer |
| `summary` | null |
| `description` | string |
| `ingredients` | null |
| `warranty` | null |
| `returns` | string |
| `categories` | list |
| `breadcrumbs` | list |
| `specs` | list |
| `productType` | string |
| `promotions` | list |
| `images` | list |
| `stockStatus` | string |
| `stockLevel` | integer |
| `isProductAvailable` | boolean |
| `purchasable` | boolean |
| `availableForPickup` | boolean |
| `warehouseFulfilled` | boolean |
| `departmentNumber` | string |
| `maxOrderQuantity` | integer |
| `minOrderQuantity` | integer |
| `requiresAgeVerification` | boolean |
| `hasVariants` | boolean |
| `searchMode` | string |
| `wasPrice` | null |

---

[← All scrapers](../../README.md)
