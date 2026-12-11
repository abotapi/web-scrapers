# Ponto Frio Scraper

Scrape Ponto Frio Brazil (pontofrio.com.br) by keyword, department or URL. Extract BRL prices, discounts, Pix prices, instalments, stock, sellers, brands, EANs, ratings, images, specs, variants and reviews. Supports filters, price and stock tracking, and chat alerts.

**[Open Ponto Frio Scraper on Apify](https://apify.com/abotapi/pontofrio-com-br-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~pontofrio-com-br-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "queries": ["geladeira"], "minRating": "0", "sortBy": "relevance", "maxReviewsPerProduct": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `queries` | array | Search keywords |
| `term` | string | Search keyword (alias) |
| `urls` | array | Store links or product codes |
| `categories` | array | Department |
| `brands` | array | Brand |
| `minPrice` | integer | Minimum price (BRL) |
| `maxPrice` | integer | Maximum price (BRL) |
| `minDiscountPercent` | integer | Minimum discount (%) |
| `minRating` | string | Minimum average rating |
| `minInstallments` | integer | Minimum interest-free-eligible instalm |
| `interestFreeInstallmentsOnly` | boolean | Only interest-free instalments |
| `inStockOnly` | boolean | Only products that can be ordered |
| `sortBy` | string | Sort by |
| `fetchDetails` | boolean | Fetch product details |
| `includeReviews` | boolean | Include customer reviews |
| `maxReviewsPerProduct` | integer | Max reviews per product |
| `maxItems` | integer | Max products |
| `maxPages` | integer | Max result pages per keyword or link |
| `startPage` | integer | Start page |
| `failOnNoResults` | boolean | Fail when nothing is found |
| `ignoreSiteFailures` | boolean | Succeed even if the site refused every |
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

Full details on the [scraper page](https://apify.com/abotapi/pontofrio-com-br-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `productId` | string |
| `productGroupId` | string |
| `title` | string |
| `brand` | string |
| `brandId` | string |
| `url` | string |
| `categoryName` | string |
| `categoryPath` | list |
| `categoryIds` | list |
| `price` | float |
| `originalPrice` | float |
| `discountPercent` | integer |
| `discountAmount` | float |
| `listPrice` | float |
| `currency` | string |
| `onSale` | boolean |
| `cashPrice` | integer |
| `cashPriceLabel` | string |
| `cashDiscountPercent` | integer |
| `hasPixDiscount` | boolean |
| `hasBoletoDiscount` | boolean |
| `installmentText` | string |
| `installmentCount` | integer |
| `installmentValue` | float |
| `installmentInterestFree` | boolean |
| `installmentOptions` | list |
| `inStock` | boolean |
| `availability` | object |
| `pickupInStore` | boolean |
| `deliveryEstimate` | null |
| `shippingCost` | null |
| `sellerId` | string |
| `sellerName` | string |
| `sellerCount` | integer |
| `offerCount` | integer |
| `minOfferPrice` | integer |
| `maxOfferPrice` | float |
| `image` | string |
| `images` | list |
| `videos` | list |

---

[← All scrapers](../../README.md)
