# ETMall Taiwan Scraper

Scrape ETMall (etmall.com.tw) products by keyword, category, campaign, shop hall or URL. Extract list prices, sale prices, discounts, stock, tags, shop details, delivery and payment options, installments, variants, specifications and promotions.

**[Open ETMall Taiwan Scraper on Apify](https://apify.com/abotapi-labs/etmall-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi-labs~etmall-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["iphone"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search terms |
| `categories` | array | Categories |
| `minPrice` | number | Minimum price (TWD) |
| `maxPrice` | number | Maximum price (TWD) |
| `sortBy` | string | Sort results by |
| `inStockOnly` | boolean | In stock only |
| `urls` | array | ETMall links |
| `fetchDetails` | boolean | Fetch full product details |
| `maxPages` | integer | Max pages per source |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Exclude already delivered rows |
| `changeScope` | string | Change scope (incremental mode only) |
| `compactUpdates` | boolean | Compact UPDATED rows (incremental mode |
| `expireAfterMissedScans` | integer | Expire after missed scans (incremental |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `chatBotToken` | string | Chat bot token |
| `chatBotChatId` | string | Chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi-labs/etmall-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `title` | string |
| `url` | string |
| `imageUrl` | string |
| `images` | list |
| `marketingPrice` | integer |
| `finalPrice` | integer |
| `finalPriceCN` | integer |
| `discountRate` | integer |
| `discountPercent` | integer |
| `currency` | string |
| `productTags` | list |
| `promoTags` | list |
| `badges` | list |
| `salesSubTitle` | string |
| `highlights` | list |
| `categoryName` | string |
| `categoryPath` | list |
| `categoryIds` | list |
| `brandName` | string |
| `shopId` | string |
| `shopName` | string |
| `shopUrl` | string |
| `shopFlag` | integer |
| `shipFrom` | string |
| `shipmentMethods` | list |
| `shippingFees` | list |
| `paymentTypes` | list |
| `installment` | null |
| `stockStatus` | string |
| `purchasable` | boolean |
| `isPreorder` | boolean |
| `maxPerOrder` | integer |
| `variants` | list |
| `specs` | object |
| `description` | null |
| `descriptionImages` | list |
| `ehsCoin` | object |
| `videos` | list |
| `activities` | list |

---

[← All scrapers](../../README.md)
