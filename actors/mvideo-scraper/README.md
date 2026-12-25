# M.Video Scraper

Scrape M.Video (mvideo.ru), the Russian electronics and home appliance retailer: prices, sale and promo prices, discounts, bonus roubles, stock flags, specifications, galleries, variants, ratings, documents and store locations. Search by keyword, pick categories or paste links.

**[Open M.Video Scraper on Apify](https://apify.com/abotapi/mvideo-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~mvideo-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["телевизор"], "sortBy": "relevance", "condition": "any", "categories": ["1682"], "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `sortBy` | string | Sort by |
| `sortOrder` | string | Sort order (alias) |
| `brands` | array | Brands |
| `inStockOnly` | boolean | In stock only |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `minRating` | number | Minimum rating |
| `minDiscount` | integer | Minimum discount, % |
| `condition` | string | Condition |
| `sellers` | array | Sellers |
| `categories` | array | Categories |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch reviews |
| `maxReviews` | integer | Max reviews per product |
| `maxPages` | integer | Max pages |
| `maxItems` | integer | Max items |
| `failOnEmpty` | boolean | Fail when nothing matches |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products already delivered by ear |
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

Full details on the [scraper page](https://apify.com/abotapi/mvideo-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `productId` | string |
| `url` | string |
| `name` | string |
| `nameTranslit` | string |
| `brandName` | string |
| `brandId` | string |
| `modelName` | string |
| `categoryId` | string |
| `categoryName` | string |
| `categoryPath` | list |
| `categoryPathIds` | list |
| `description` | string |
| `specifications` | list |
| `keySpecs` | list |
| `image` | string |
| `images` | list |
| `images3d` | list |
| `variants` | list |
| `usedProductType` | null |
| `productType` | string |
| `isPreorder` | boolean |
| `soldOut` | boolean |
| `inStock` | boolean |
| `cityName` | string |
| `availableOnlyInRetailStore` | boolean |
| `showCase` | boolean |
| `isPrepayment` | boolean |
| `ratingStar` | float |
| `ratingCount` | integer |
| `weightKg` | float |
| `sellerId` | string |
| `sellerName` | string |
| `certificates` | list |
| `instructions` | list |
| `videos` | list |
| `brandNameTranslit` | string |
| `materialSource` | string |
| `multiofferCount` | integer |
| `otherOffers` | list |

---

[← All scrapers](../../README.md)
