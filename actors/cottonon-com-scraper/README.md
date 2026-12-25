# Cotton On Group Scraper

Scrapes Cotton On Group(cottonon.com) brands, including Cotton On, Body, Kids, Typo, Factorie and Supre. Extract product names, prices, colours, sizes, sale and gift listings, descriptions and customer reviews. Supports keyword search, URLs, sorting and scheduled change tracking.

**[Open Cotton On Group Scraper on Apify](https://apify.com/abotapi/cottonon-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~cottonon-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "urls", "urls": ["https://cottonon.com/AU/co/women/womens-clothing/womens-tops/", "https://cottonon.com/AU/kids/kids-boys-1-8/boys-1-8-clothing/", "https://cottonon.com/AU/typo/typo-shop-all/", "https://cottonon.com/AU/factorie/f-shop-all/", "https://cottonon.com/AU/co/co-sale/", "https://cottonon.com/AU/co/co-gifts/", "https://cottonon.com/AU/hold-me-cami/2060406-02.html", "https://cottonon.com/AU/show-variation/?pid=6338872-01&originalPid=6338872-01", "https://cottonon.com/AU/search/?q=denim+shorts", "https://cottonon.com/AU/co/women/womens-clothing/womens-tops/?start=60&sz=60&srule=price_low_to_high", "https://cottonon.com/AU/typo/typo-shop-all/?start=24", "https://cottonon.com/NZ/co/women/womens-clothing/womens-tops/", "https://cottonon.com/SG/co/women/womens-clothing/womens-tops/", "https://cottonon.com/AU/search/?q=denim+shorts&start=60&srule=price_low_to_high", "https://cottonon.com/AU/co/women/", "https://cottonon.com/AU/supre/"], "searchTerms": ["denim shorts"], "market": "AU", "sort": "relevance", "maxReviews": 10, "maxItems": 10, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `urls` | array | Catalog links (any mix) |
| `searchTerms` | array | Keywords |
| `market` | string | Market |
| `sort` | string | Sort |
| `fetchDetails` | boolean | Fetch product details |
| `fetchReviews` | boolean | Fetch member reviews |
| `maxReviews` | integer | Max reviews per product |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/cottonon-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordId` | string |
| `productId` | string |
| `familyId` | string |
| `url` | string |
| `title` | string |
| `brand` | string |
| `brandId` | string |
| `color` | string |
| `price` | float |
| `wasPrice` | null |
| `discountPercent` | null |
| `discountPercentage` | null |
| `currency` | string |
| `categories` | list |
| `categoryPath` | list |
| `description` | string |
| `imageUrl` | string |
| `imageAltUrl` | string |
| `imageUrls` | list |
| `ean` | string |
| `eans` | list |
| `rmsDivision` | string |
| `rmsDepartment` | string |
| `rmsCategory` | string |
| `sourceKind` | string |
| `sourceLabel` | string |
| `position` | integer |
| `listName` | string |
| `colorCount` | integer |
| `colorName` | string |
| `colors` | list |
| `sizes` | list |
| `sizesUnavailable` | list |
| `fitFeedback` | string |
| `sizeNote` | string |
| `availability` | string |
| `reviewsAverage` | float |
| `reviewsCount` | integer |
| `reviewsRecommended` | null |
| `ratingDistribution` | list |

---

[← All scrapers](../../README.md)
