# Fashion Catalog Scraper

Scrape products across 21 fashion brands and retailers, including Zara, UNIQLO, ASOS, SHEIN, Mango and REVOLVE. Extract prices, discounts, sizes, stock, product details and assortment data. Search by keyword or URL, compare offers and export to JSON, CSV, Excel or API.

**[Open Fashion Catalog Scraper on Apify](https://apify.com/abotapi/fashion-catalog-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~fashion-catalog-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "retailerGroup": "custom", "retailers": ["fashionnova", "prettylittlething"], "keywords": ["black dress"], "market": "auto", "maxItems": 10, "maxReviews": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `retailerGroup` | string | Which stores should we search |
| `retailers` | array | Retailers |
| `keywords` | array | Search phrases |
| `urls` | array | Product and listing links |
| `market` | string | Market |
| `categories` | array | Categories |
| `brands` | array | Product brands |
| `colorFamilies` | array | Colour families |
| `colors` | array | Colours |
| `sizes` | array | Sizes |
| `inStockOnly` | boolean | In stock only |
| `saleOnly` | boolean | Discounted listings only |
| `currency` | string | Currency filter |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `maxItems` | integer | Total product limit |
| `maxItemsPerRetailer` | integer | Limit per retailer |
| `fetchDetails` | boolean | Include product details |
| `fetchReviews` | boolean | Include customer reviews with product  |
| `maxReviews` | integer | Maximum reviews per product |
| `proxy` | object | Proxy configuration |
| `revolveProxyUrl` | string | Dedicated REVOLVE proxy URL (optional) |
| `excludeAlreadyDelivered` | boolean | Skip products delivered by earlier run |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/fashion-catalog-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `offerId` | string |
| `productId` | string |
| `retailer` | string |
| `site` | string |
| `market` | string |
| `brand` | string |
| `name` | string |
| `title` | string |
| `url` | string |
| `category` | string |
| `categoryRaw` | string |
| `color` | string |
| `price` | float |
| `originalPrice` | integer |
| `currency` | string |
| `currencyRaw` | string |
| `discountPercent` | integer |
| `isSale` | boolean |
| `inStock` | boolean |
| `variants` | list |
| `sizes` | list |
| `availableSizes` | list |
| `image` | string |
| `galleryImages` | list |
| `description` | string |
| `materials` | null |
| `care` | null |
| `fit` | null |
| `occasion` | list |
| `rating` | null |
| `ratingCount` | null |
| `details` | object |
| `sourceTarget` | string |
| `scrapedAt` | string |
| `sourceProductId` | string |
| `styleId` | null |
| `seller` | null |
| `sourceMode` | string |
| `matchedQueries` | list |
| `categoryPathRaw` | list |

---

[← All scrapers](../../README.md)
