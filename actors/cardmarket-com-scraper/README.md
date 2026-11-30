# Cardmarket Scraper

Scrape Cardmarket trading cards by keyword or URL. Extract price guides, trends, 30/7/1-day averages, daily price history, seller offers and prices. Includes seller ratings and customer feedback for market research, price monitoring and trading card analysis.

**[Open Cardmarket Scraper on Apify](https://apify.com/abotapi/cardmarket-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~cardmarket-com-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "game": "Pokemon", "searchStrings": ["Blastoise ex"], "maxItems": 10, "proxyConfiguration": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `game` | string | Game |
| `searchStrings` | array | Search strings |
| `urls` | array | Cardmarket links |
| `fetchDetails` | boolean | Fetch price guide per card |
| `maxOffers` | integer | Max offers per card |
| `fetchSellerFeedback` | boolean | Fetch seller feedback |
| `maxFeedback` | integer | Max feedback entries per seller |
| `maxItems` | integer | Max items |
| `proxyConfiguration` | object | Proxy configuration |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/cardmarket-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `kind` | string |
| `title` | string |
| `game` | string |
| `expansion` | null |
| `rarity` | null |
| `fromPrice` | float |
| `imageUrl` | null |
| `url` | string |
| `sourceType` | string |
| `sourceTitle` | string |
| `sourceUrl` | string |
| `scrapedAt` | string |
| `position` | integer |
| `detailFetched` | boolean |
| `offers` | list |
| `productId` | string |
| `availableCount` | integer |
| `priceTrend` | float |
| `avg30` | float |
| `avg7` | float |
| `avg1` | float |
| `chart30d` | list |
| `chart14d` | list |
| `offersCount` | integer |

---

[← All scrapers](../../README.md)
