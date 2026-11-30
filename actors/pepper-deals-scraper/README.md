# Pepper Deals Scraper

Scrape deals from dealabs (FR), mydealz (DE), hotukdeals (UK), chollometro (ES) and pepper.pl (PL). Extract prices, discounts, community temperatures, comments and deal details. Supports hot and newest feeds, categories, keyword searches and URLs.

**[Open Pepper Deals Scraper on Apify](https://apify.com/abotapi/pepper-deals-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~pepper-deals-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "hot", "markets": ["FR", "DE", "UK", "ES", "PL"], "keywords": ["nintendo switch"], "categories": ["electronics"], "maxComments": 10, "sortBy": "relevance", "maxItems": 10, "maxPages": 1}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `markets` | array | Markets |
| `keywords` | array | Keywords |
| `categories` | array | Categories |
| `links` | array | Deal, feed or category links |
| `fetchDetails` | boolean | Fetch deal details |
| `fetchComments` | boolean | Fetch comment threads |
| `maxComments` | integer | Comments per deal |
| `minTemperature` | integer | Minimum temperature |
| `hideExpired` | boolean | Hide expired deals |
| `sortBy` | string | Sort search results by |
| `timeFrame` | integer | Search period |
| `publishedAfter` | string | Published after |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per feed |
| `proxyConfiguration` | object | Proxy configuration |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/pepper-deals-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordId` | string |
| `threadId` | string |
| `market` | string |
| `title` | string |
| `titleSlug` | string |
| `dealUrl` | string |
| `shareableLink` | string |
| `type` | string |
| `status` | string |
| `price` | integer |
| `currency` | string |
| `originalPrice` | integer |
| `nextBestPrice` | integer |
| `discountPercent` | integer |
| `discountType` | null |
| `temperature` | float |
| `temperatureLevel` | string |
| `commentCount` | integer |
| `isExpired` | boolean |
| `isNew` | boolean |
| `isHot` | boolean |
| `isPinned` | boolean |
| `isLocal` | boolean |
| `nsfw` | boolean |
| `merchantName` | string |
| `merchantId` | string |
| `merchantUrlName` | string |
| `merchantDomain` | string |
| `category` | string |
| `categorySlug` | string |
| `shippingFree` | boolean |
| `shippingPrice` | integer |
| `voucherCode` | null |
| `posterUsername` | string |
| `posterUserId` | string |
| `imageUrl` | string |
| `publishedAt` | string |
| `lastCommentAt` | string |
| `updatedAt` | string |
| `hotDate` | string |

---

[← All scrapers](../../README.md)
