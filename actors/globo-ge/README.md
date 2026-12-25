# GE Globo Scraper

Scrape GE Globo (ge.globo.com) sports news, videos, matches and content feeds. Extract structured articles, video details, match information and feed records. Ideal for sports news monitoring, match tracking, content aggregation and analysis.

**[Open GE Globo Scraper on Apify](https://apify.com/abotapi/globo-ge?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~globo-ge/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "queries": ["flamengo"], "sportsCategory": "all", "sortBy": "relevance", "maxItems": 10, "maxPages": 1, "proxyConfiguration": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Collection mode |
| `queries` | array | Search keywords |
| `searchQuery` | string | Search query (alias of keywords) |
| `sportsCategory` | string | Sports section |
| `urls` | array | GE URLs |
| `startUrls` | array | Start URLs (alias of urls) |
| `fetchDetails` | boolean | Fetch article details |
| `recordTypes` | array | Record types |
| `sortBy` | string | Sort by |
| `maxItems` | integer | Maximum records |
| `maxPages` | integer | Maximum pages |
| `proxyConfiguration` | object | Proxy configuration |
| `requestTimeoutSecs` | integer | Request timeout (seconds) |
| `excludeAlreadyDelivered` | boolean | Skip records already delivered |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/globo-ge?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `url` | string |
| `title` | string |
| `summary` | string |
| `publishedAt` | string |
| `modifiedAt` | string |
| `species` | string |
| `source` | string |
| `recordType` | string |
| `thumbnailUrl` | string |
| `durationSeconds` | integer |
| `scrapedAt` | string |
| `slug` | string |
| `sourceUrl` | string |

---

[← All scrapers](../../README.md)
