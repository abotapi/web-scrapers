# eBay Scraper

Track eBay auctions, bid changes, Buy It Now prices and closing times across 16 marketplaces. Filter category and seller listings by title and bid count. Check known auction links for confirmed sales. Export item details, seller feedback and scheduled bid snapshots.

**[Open eBay Scraper on Apify](https://apify.com/abotapi/ebay-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~ebay-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "marketplace": "com", "categoryId": "177", "buyingFormat": "any", "itemLocation": "default", "sortBy": "best_match", "itemCondition": "any", "maxReviewsPerProduct": 10, "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `sellerUsernames` | array | Sellers |
| `marketplace` | string | Marketplace |
| `categoryId` | string | Category id |
| `condition` | array | Condition |
| `buyingFormat` | string | Buying format |
| `minBids` | integer | Minimum bids |
| `maxBids` | integer | Maximum bids |
| `includeKeywords` | array | Required title keywords |
| `excludeKeywords` | array | Exclude title keywords |
| `minPrice` | integer | Minimum price |
| `maxPrice` | integer | Maximum price |
| `freeShippingOnly` | boolean | Free delivery only |
| `freeReturnsOnly` | boolean | Free returns only |
| `returnsAcceptedOnly` | boolean | Returns accepted only |
| `itemLocation` | string | Item location |
| `sortBy` | string | Sort by |
| `sortOrder` | string | Sort order (alias of Sort by) |
| `ebaySite` | string | eBay site (alias of Marketplace) |
| `subcategoryId` | string | Subcategory ID |
| `itemCondition` | string | Item condition (any / new / used) |
| `conditionId` | integer | Condition ID |
| `aspectFilter` | object | Item-specific filter |
| `postalCode` | string | Postal code (for nearest-first sorting |
| `urls` | array | Marketplace links |
| `minSellerFeedbackPercent` | integer | Minimum seller feedback percentage |
| `fetchDetails` | boolean | Read item pages |
| `maxReviewsPerProduct` | integer | Max seller feedback comments per listi |
| `maxItems` | integer | Max listings |
| `maxPages` | integer | Max result pages per category, seller  |
| `proxy` | object | Proxy configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/ebay-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `itemId` | string |
| `url` | string |
| `title` | string |
| `subtitle` | null |
| `condition` | string |
| `conditionId` | string |
| `brand` | string |
| `marketplace` | string |
| `price` | integer |
| `priceMax` | null |
| `priceText` | string |
| `currency` | string |
| `originalPrice` | null |
| `discountPercent` | null |
| `listingType` | string |
| `bidCount` | integer |
| `timeLeft` | null |
| `shippingCost` | float |
| `shippingText` | string |
| `freeShipping` | boolean |
| `itemLocation` | null |
| `returnsText` | null |
| `freeReturns` | null |
| `soldCount` | null |
| `sellerName` | null |
| `sellerUrl` | null |
| `sellerFeedbackPercent` | null |
| `sellerFeedbackCount` | null |
| `badges` | list |
| `imageUrl` | string |
| `attributes` | list |
| `auctionEndTime` | string |
| `pageNumber` | integer |
| `sourceUrl` | string |
| `sellerUsername` | null |
| `images` | null |
| `itemSpecifics` | null |
| `categoryPath` | null |
| `paymentMethods` | null |
| `mpn` | null |

---

[← All scrapers](../../README.md)
