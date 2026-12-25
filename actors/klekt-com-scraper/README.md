# SSF Shop Scraper

Scrape SSF SHOP (ssfshop.com) Korean fashion brands including BEANPOLE, 8 SECONDS, KUHO and more. Search by keyword, category, brand or URL. Extract prices, discounts, sizes, stock, low-stock counts, images, ratings and member reviews. Export to JSON, CSV, Excel or API.

**[Open SSF Shop Scraper on Apify](https://apify.com/abotapi/klekt-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~klekt-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "urls", "searchTerms": ["니트"], "sortBy": "relevance", "urls": ["https://www.ssfshop.com/New-In/list?dspCtgryNo=SFMA41A14", "https://www.ssfshop.com/New-In/list?dspCtgryNo=SFMA41A14&currentPage=2", "https://www.ssfshop.com/New-In/list?dspCtgryNo=SFMA41A14&sortColumn=LWET_PRC_SEQ", "https://www.ssfshop.com/8seconds/main?dspCtgryNo=&brandShopNo=BDMA07A01&brndShopId=8SBSS", "https://www.ssfshop.com/search/result?keyword=%EB%82%A8%EB%B0%94%EC%A7%80", "https://www.ssfshop.com/8-seconds/GM0025062354402/good"], "maxReviews": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Keywords |
| `sortBy` | string | Sort |
| `urls` | array | Links (any mix) |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch member reviews |
| `maxReviews` | integer | Max reviews per product |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per source |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/klekt-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordId` | string |
| `productId` | string |
| `url` | string |
| `title` | string |
| `brand` | string |
| `brandName` | string |
| `brandId` | string |
| `designGroupNo` | string |
| `price` | integer |
| `wasPrice` | integer |
| `discountPercent` | integer |
| `currency` | string |
| `rating` | null |
| `reviewCount` | null |
| `likeCount` | null |
| `soldOutCard` | boolean |
| `imageUrl` | string |
| `hoverImageUrl` | string |
| `imageUrls` | list |
| `color` | null |
| `colors` | list |
| `sizes` | list |
| `sizesUnavailable` | list |
| `options` | list |
| `description` | string |
| `descriptionImages` | list |
| `membersOnly` | boolean |
| `material` | string |
| `categoryPath` | string |
| `styleCode` | string |
| `releaseDate` | string |
| `soldOut` | boolean |
| `reviewsAverage` | null |
| `reviewsCount` | null |
| `reviews` | list |
| `sourceKind` | string |
| `sourceLabel` | string |
| `position` | integer |
| `listName` | string |
| `detailFetched` | boolean |

---

[← All scrapers](../../README.md)
