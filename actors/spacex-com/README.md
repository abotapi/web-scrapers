# 5channel (5ch.net) Scraper

Scrape 5channel (5ch.net), Japan's anonymous forum, across 900+ boards. Browse live thread feeds, search thread titles across selected boards, and extract full discussions with every post, author ID, date and text. Ideal for Japanese community research and sentiment analysis.

**[Open 5channel (5ch.net) Scraper on Apify](https://apify.com/abotapi/spacex-com?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~spacex-com/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "maxPages": 1, "proxyConfiguration": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `keywords` | array | Search keywords (Search mode) |
| `urls` | array | Board and thread links (URL mode) |
| `maxThreads` | integer | Threads per scope |
| `minReplies` | integer | Min replies |
| `maxPages` | integer | Max threads per board feed |
| `includeThreadDetails` | boolean | Read full thread text |
| `includePosts` | boolean | Include posts |
| `maxPostsPerThread` | integer | Posts per thread |
| `proxyConfiguration` | object | Proxy configuration |
| `expireAfterMissedScans` | integer | Scans before a missing thread counts a |
| `compactUpdates` | boolean | Compact updated rows (incremental mode |
| `excludeAlreadyDelivered` | boolean | Exclude threads delivered in previous  |
| `notifyOnlyChanges` | boolean | Alert on new rows only |
| `notificationLimit` | integer | Alert cap per run |
| `slackWebhookUrl` | string | Slack webhook URL |
| `discordWebhookUrl` | string | Discord webhook URL |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/spacex-com?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordId` | string |
| `threadId` | string |
| `url` | string |
| `board` | string |
| `boardHost` | string |
| `source` | string |
| `postsFetched` | integer |
| `detailFetched` | boolean |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
