# Ruten Scraper

Scrape Ruten (ruten.com.tw), Taiwan's eBay-style auction marketplace: listings with price ranges, stock and sold counts, bid info, shipping costs, payment options, post/close times, seller store names and credit. Keyword search or paste item links.

**[Open Ruten Scraper on Apify](https://apify.com/abotapi/ruten-com-tw-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~ruten-com-tw-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchKeywords": ["ps5"], "sortBy": "relevance", "maxItems": 10, "proxyConfiguration": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchKeywords` | array | Search keywords |
| `sortBy` | string | Sort by |
| `listingUrls` | array | Item links |
| `maxItems` | integer | Max items |
| `fetchSellers` | boolean | Fetch seller profiles |
| `proxyConfiguration` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/ruten-com-tw-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `recordId` | string |
| `productId` | string |
| `url` | string |
| `query` | string |
| `merchFlags` | object |
| `currency` | string |
| `detailFetched` | boolean |
| `name` | string |
| `price` | integer |
| `priceMax` | integer |
| `categoryId` | string |
| `sellerId` | string |
| `imageUrl` | string |
| `imageUrls` | list |
| `stockQty` | integer |
| `soldQty` | integer |
| `saleType` | string |
| `isBid` | boolean |
| `paymentCodes` | string |
| `shippingCost` | integer |
| `postedAt` | string |
| `closesAt` | null |
| `preOrderShipDate` | null |
| `bidInfo` | null |
| `bidRecord` | integer |
| `hasSpecs` | boolean |
| `hasVideo` | boolean |
| `sellerNick` | string |
| `storeName` | string |
| `sellerCredit` | integer |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
