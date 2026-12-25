# LuLu Hypermarket Scraper

Scrape LuLu Hypermarket (luluhypermarket.com) grocery and general merchandise across the UAE, Saudi Arabia, Qatar, Oman, Kuwait and Bahrain in English or Arabic: prices, discounts, stock, EANs, nutrition flags, variants and per-market shipping. Search by keyword or paste category links.

**[Open LuLu Hypermarket Scraper on Apify](https://apify.com/abotapi/luluhypermarket-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~luluhypermarket-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["milk"], "market": "AE", "language": "en", "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search keywords |
| `market` | string | Market |
| `language` | string | Language |
| `sortBy` | string | Sort by |
| `brands` | array | Brands |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `minDiscount` | integer | Minimum discount (%) |
| `inStockOnly` | boolean | In stock only |
| `urls` | array | Links to read |
| `fetchDetails` | boolean | Fetch product details |
| `includeFacets` | boolean | Include filter groups |
| `maxPages` | integer | Max pages (does not cap on its own) |
| `maxItems` | integer | Max items |
| `maxItemsPerSearch` | integer | Max items per keyword or link |
| `proxy` | object | Proxy configuration |
| `startUrls` | array | Start URLs (alias of Links to read) |
| `proxyConfiguration` | object | Proxy configuration (alias) |
| `excludeAlreadyDelivered` | boolean | Skip products already delivered |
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

Full details on the [scraper page](https://apify.com/abotapi/luluhypermarket-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `kind` | string |
| `pk` | integer |
| `sku` | string |
| `base_code` | string |
| `name` | string |
| `id` | integer |
| `title` | string |
| `product_title` | string |
| `url` | string |
| `brand` | string |
| `price` | float |
| `retail_price` | float |
| `discount_amount` | integer |
| `discount_ratio` | integer |
| `currency` | string |
| `in_stock` | boolean |
| `stock` | integer |
| `unit_type` | string |
| `tax_rate` | integer |
| `product_type` | string |
| `pack_variant_type` | string |
| `pack_size_convtobuom` | null |
| `pack_size_label` | null |
| `content` | string |
| `images` | list |
| `videos` | list |
| `description` | string |
| `short_description` | string |
| `bullet_points_1_to_6` | list |
| `ean_list` | list |
| `main_ean` | string |
| `lulu_ean` | string |
| `keywords` | string |
| `category_level_1` | string |
| `category_level_2` | string |
| `category_level_3` | string |
| `lulu_product_type` | string |
| `subcategory_code` | string |
| `vegan` | boolean |
| `organic` | boolean |

---

[← All scrapers](../../README.md)
