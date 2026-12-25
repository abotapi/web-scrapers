# Auction.co.kr Scraper

Scrape Auction Korea (auction.co.kr) products by keyword, category or URL. Extract selling prices, list prices, coupon prices, discounts, delivery details, reward points, ratings, seller information and category codes. Ideal for Korean e-commerce price monitoring and competitor analysis.

**[Open Auction.co.kr Scraper on Apify](https://apify.com/abotapi/auction-co-kr-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~auction-co-kr-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": ["노트북"], "categories": ["22160000"], "deliveryFilter": "any", "sortBy": "rank", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["UNBLOCKER"]}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | array | Search terms |
| `categories` | array | Category codes |
| `brandCodes` | array | Brand codes |
| `deliveryFilter` | string | Delivery |
| `productFilters` | array | Product type filters |
| `sortBy` | string | Sort results by |
| `minPrice` | number | Minimum price (KRW) |
| `maxPrice` | number | Maximum price (KRW) |
| `officialStoreOnly` | boolean | Official stores only |
| `urls` | array | Auction links |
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

Full details on the [scraper page](https://apify.com/abotapi/auction-co-kr-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `item_no` | string |
| `listing_url` | string |
| `name` | string |
| `image_url` | string |
| `brand` | string |
| `search_keyword` | string |
| `listing_tier` | string |
| `listing_tier_label` | string |
| `is_ad` | boolean |
| `is_official_store` | boolean |
| `currency` | string |
| `price` | integer |
| `price_label` | null |
| `original_price` | integer |
| `coupon_discounted_price` | integer |
| `discount_rate` | integer |
| `is_free_delivery` | boolean |
| `delivery_info` | string |
| `arrival_guarantee` | null |
| `reward_program` | string |
| `reward_text` | string |
| `benefit_tags` | list |
| `item_tags` | list |
| `event_tags` | list |
| `tags` | list |
| `satisfaction_rate` | integer |
| `item_score` | float |
| `review_count` | integer |
| `purchase_count` | integer |
| `reviews_url` | string |
| `category_l_code` | string |
| `category_m_code` | string |
| `category_s_code` | string |
| `category_d_code` | null |
| `seller_id` | string |
| `seller_name` | string |
| `seller_store_url` | string |
| `seller_grade_badge_url` | null |
| `seller_grade_tags` | list |
| `seller_badge` | null |

---

[← All scrapers](../../README.md)
