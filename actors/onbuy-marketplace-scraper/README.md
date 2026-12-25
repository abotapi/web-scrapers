# OnBuy Scraper

Scrape OnBuy listings by keyword search or by pasting search, category, brand, shop or product links. Returns product price, cashback percentage, brand, images and full category breadcrumbs, with recurring-update support so you can monitor price and listing changes over time.

**[Open OnBuy Scraper on Apify](https://apify.com/abotapi/onbuy-marketplace-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~onbuy-marketplace-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "locations": ["gb"], "searchTerms": ["desk"], "sortBy": "relevance", "maxPages": 1, "maxItems": 10, "proxyConfiguration": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `locations` | array | Storefront |
| `searchTerms` | array | Search terms |
| `sortBy` | string | Sort by |
| `minPrice` | number | Minimum price (optional) |
| `maxPrice` | number | Maximum price (optional) |
| `urls` | array | OnBuy links |
| `fetchDetails` | boolean | Read product detail pages |
| `maxPages` | integer | Max pages per source |
| `maxItems` | integer | Max items |
| `proxyConfiguration` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip listings delivered by earlier run |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/onbuy-marketplace-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `product_id` | string |
| `title` | string |
| `detail_url` | string |
| `brand` | string |
| `brand_name` | string |
| `brand_slug` | null |
| `brand_url` | null |
| `category_breadcrumbs` | list |
| `category_ids` | list |
| `category_id` | string |
| `category_name` | string |
| `parent_category_id` | string |
| `category_breadcrumb_path` | string |
| `subcategory_group_id` | null |
| `currency_code` | string |
| `site_currency` | string |
| `images` | list |
| `price_current` | float |
| `price_was` | float |
| `saving_percent` | float |
| `cashback_percent` | integer |
| `variation_id` | string |
| `condition` | string |
| `listing_condition` | string |
| `description_summary_bullets` | null |
| `description_long_text` | string |
| `features` | null |
| `tags` | null |
| `delivery_method` | string |
| `delivery_cost` | integer |
| `delivery_estimate_date_range` | string |
| `free_delivery_flag` | boolean |
| `returns_days` | integer |
| `free_returns_flag` | null |
| `payment_protection_days` | integer |
| `rating_avg` | null |
| `review_count` | null |
| `related_product_ids` | list |
| `stock_quantity` | null |
| `listing_id` | string |

---

[← All scrapers](../../README.md)
