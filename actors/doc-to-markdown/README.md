# Mumsnet Scraper

Scrape Mumsnet (mumsnet.com) parenting discussions by keyword or board. Search posts and replies across 245 Talk boards, browse threads with seven sorting options, and extract full thread text, quotes, polls and all replies for community research and sentiment analysis.

**[Open Mumsnet Scraper on Apify](https://apify.com/abotapi/doc-to-markdown?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~doc-to-markdown/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "keywords": ["toddler sleep"], "searchType": "op", "orderBy": "recently-updated", "maxPages": 1, "proxyConfiguration": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `keywords` | array | Search keywords (Search mode) |
| `searchType` | string | What to match (Search mode) |
| `urls` | array | Board and thread links (URL mode) |
| `orderBy` | string | Board feed order (URL mode) |
| `maxThreads` | integer | Threads per scope |
| `dateFrom` | string | From date |
| `dateTo` | string | To date |
| `minReplies` | integer | Min replies |
| `maxPages` | integer | Max pages per board feed |
| `includeThreadDetails` | boolean | Full thread text and facts |
| `includeReplies` | boolean | Include replies |
| `maxRepliesPerThread` | integer | Replies per thread |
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

Full details on the [scraper page](https://apify.com/abotapi/doc-to-markdown?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordId` | string |
| `threadId` | integer |
| `postUrl` | string |
| `boardSlug` | string |
| `boardName` | string |
| `title` | string |
| `author` | string |
| `date` | string |
| `updatedAt` | string |
| `replyCount` | integer |
| `tags` | list |
| `text` | string |
| `linkCount` | integer |
| `source` | string |
| `repliesFetched` | integer |
| `detailFetched` | boolean |
| `searchKeyword` | string |
| `replies` | list |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
