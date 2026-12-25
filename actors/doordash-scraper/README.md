# DoorDash Scraper

Find DoorDash restaurants, grocery stores and retailers by city, address or keyword. Compare menu prices, delivery fees and ratings. Export store locations, opening hours and review previews to CSV, Excel or JSON.

**[Open DoorDash Scraper on Apify](https://apify.com/abotapi/doordash-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~doordash-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "storeNames": ["Woolworths", "ALDI", "IGA", "Coles"], "search": ["pizza"], "storeType": "any", "minRating": "any", "maxReviews": 10, "maxPages": 1, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "US"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `location` | string | Postcode, city or delivery address |
| `storeNames` | array | Store names |
| `search` | array | Search queries |
| `urls` | array | Store URLs or IDs |
| `storeType` | string | Store category |
| `ratedOnly` | boolean | Rated stores only |
| `minRating` | string | Minimum rating |
| `dealsOnly` | boolean | Deals only |
| `fastDeliveryOnly` | boolean | Delivery within 30 minutes |
| `includeMenu` | boolean | Include menu |
| `includeBusiness` | boolean | Include contact & hours |
| `includeReviews` | boolean | Include reviews |
| `maxReviews` | integer | Max reviews per store |
| `maxProductsPerStore` | integer | Retail products per branch |
| `maxStores` | integer | Max stores |
| `maxPages` | integer | Max search pages |
| `proxy` | object | Proxy |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/doordash-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `storeId` | string |
| `name` | string |
| `url` | string |
| `description` | string |
| `storeBio` | null |
| `isConvenience` | boolean |
| `isShippingOnly` | boolean |
| `rating` | float |
| `ratingCount` | integer |
| `ratingCountDisplay` | string |
| `priceTier` | string |
| `priceRange` | integer |
| `cuisines` | list |
| `currency` | string |
| `isDashpass` | boolean |
| `offersDelivery` | boolean |
| `offersPickup` | boolean |
| `offersCatering` | boolean |
| `offersGroupOrder` | boolean |
| `offersScheduling` | boolean |
| `additionalImages` | list |
| `etaMinutes` | integer |
| `pickupEtaMinutes` | integer |
| `deliveryFee` | string |
| `coverImageUrl` | string |
| `coverSquareImageUrl` | string |
| `businessHeaderImageUrl` | string |
| `photoCountText` | string |
| `businessId` | string |
| `businessName` | string |
| `businessLink` | string |
| `businessTags` | list |
| `distance` | string |
| `latitude` | float |
| `longitude` | float |
| `city` | string |
| `state` | string |
| `street` | string |
| `displayAddress` | string |
| `timezone` | string |

---

[← All scrapers](../../README.md)
