# Books.com.tw Scraper

Scrape Books.com.tw (博客來) books, e-books, magazines, music and merchandise by keyword, category or URL. Extract prices, discounts, authors, publishers, ISBNs, ratings, bestseller rankings, descriptions and tables of contents. Ideal for book research and price comparison.

**[Open Books.com.tw Scraper on Apify](https://apify.com/abotapi-labs/books-com-tw-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~books-com-tw-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["python"], "categories": ["日本文學"], "searchCategory": "all", "sortBy": "relevance", "maxReviews": 10, "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "TW"}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search terms |
| `categories` | array | Categories to browse (name or code) |
| `searchCategory` | string | Search within |
| `authorOnly` | boolean | Match author names only |
| `sortBy` | string | Sort results by |
| `minPrice` | integer | Minimum price (TWD) |
| `maxPrice` | integer | Maximum price (TWD) |
| `fastDeliveryOnly` | boolean | Only fast delivery items |
| `urls` | array | books.com.tw URLs |
| `fetchDetails` | boolean | Fetch full product details |
| `maxReviews` | integer | Max reviews per product |
| `maxPages` | integer | Max pages per source |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Exclude already delivered products |
| `changeScope` | string | Change scope (incremental mode only) |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Expire after missed scans (incremental |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `chatBotToken` | string | Telegram bot token |
| `chatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi-labs/books-com-tw-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `productId` | string |
| `url` | string |
| `title` | string |
| `originalTitle` | null |
| `itemType` | string |
| `itemTypeLabel` | string |
| `authors` | list |
| `authorSearchUrls` | list |
| `translators` | null |
| `illustratorsEditors` | null |
| `publisher` | string |
| `publisherId` | string |
| `publisherUrl` | string |
| `series` | null |
| `publishDate` | string |
| `language` | string |
| `isbn` | string |
| `binding` | string |
| `pages` | integer |
| `bookSize` | null |
| `dimensions` | string |
| `contentRating` | string |
| `printing` | string |
| `edition` | string |
| `publicationPlace` | string |
| `categoryPath` | list |
| `listPrice` | integer |
| `salePrice` | integer |
| `discountPercent` | integer |
| `currency` | string |
| `promoEndDate` | null |
| `availability` | string |
| `rating` | integer |
| `reviewCount` | integer |
| `reviews` | list |
| `reviewsDelivered` | integer |
| `imageUrl` | string |
| `images` | list |
| `description` | string |
| `authorBio` | null |

---

[← All scrapers](../../README.md)
