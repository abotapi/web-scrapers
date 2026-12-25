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
  -d '{"mode": "catalog", "game": "Pokemon", "searchStrings": ["Blastoise ex"], "minCondition": "any", "language": "any", "sellerCountry": "any", "maxResults": 10, "maxItems": 10}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `game` | string | Game |
| `searchStrings` | array | Search strings |
| `catalogFallback` | boolean | Use daily prices if Full keyword searc |
| `urls` | array | Cardmarket links |
| `productUrl` | string | Product URL (alias) |
| `productUrls` | array | Product URLs (alias) |
| `minCondition` | string | Minimum condition |
| `language` | string | Offer language |
| `minPrice` | number | Minimum price (EUR) |
| `maxPrice` | number | Maximum price (EUR) |
| `sellerCountry` | string | Seller country |
| `sellerSort` | string | Offer sort |
| `fetchDetails` | boolean | Fetch price guide per card |
| `maxOffers` | integer | Max offers per card |
| `maxResults` | integer | Max results (alias) |
| `fetchSellerFeedback` | boolean | Fetch seller feedback |
| `maxFeedback` | integer | Max feedback entries per seller |
| `maxItems` | integer | Max items |
| `advancedSearchBackupLimit` | integer | Magic Advanced Search  backup operatio |
| `proxyConfiguration` | object | Proxy configuration |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/cardmarket-com-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `productId` | string |
| `game` | string |
| `title` | string |
| `kind` | string |
| `category` | string |
| `expansionId` | integer |
| `catalogUpdatedAt` | string |
| `sourceType` | string |
| `sourceUrl` | string |
| `detailFetched` | boolean |
| `priceGuideUpdatedAt` | string |
| `scrapedAt` | string |
| `position` | integer |
| `priceGuideAvailable` | boolean |
| `fromPrice` | integer |
| `priceTrend` | float |
| `averagePrice` | null |
| `avg1` | integer |
| `avg7` | integer |
| `avg30` | float |
| `holoPriceTrend` | float |
| `holoFromPrice` | null |
| `cardName` | string |
| `setName` | null |
| `currency` | string |
| `price1dChangePct` | float |
| `price7dVs30dChangePct` | float |
| `rawPriceEur` | float |

---

[← All scrapers](../../README.md)
