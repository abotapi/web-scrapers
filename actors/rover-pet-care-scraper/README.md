# Slickdeals Scraper

Scrape Slickdeals (slickdeals.net) deals and forum discussions. Browse live deal feeds with prices, search thread titles across selected forums, and extract full threads with all comments, authors, badges, dates and text. No login required.

**[Open Slickdeals Scraper on Apify](https://apify.com/abotapi/rover-pet-care-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~rover-pet-care-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "keywords": ["costco"], "maxPages": 1, "proxyConfiguration": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `keywords` | array | Search keywords (Search mode) |
| `urls` | array | Forum and thread links (URL mode) |
| `maxThreads` | integer | Threads per forum |
| `minReplies` | integer | Min comments |
| `maxPages` | integer | Max feed pages per forum |
| `includeThreadDetails` | boolean | Read full thread text and comments |
| `includeComments` | boolean | Include comments |
| `maxCommentsPerThread` | integer | Comments per thread |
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

Full details on the [scraper page](https://apify.com/abotapi/rover-pet-care-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordId` | string |
| `threadId` | string |
| `url` | string |
| `forumId` | string |
| `title` | string |
| `finalPrice` | float |
| `listPrice` | float |
| `source` | string |
| `commentsFetched` | integer |
| `detailFetched` | boolean |
| `searchKeyword` | string |
| `commentAuthors` | list |
| `posterUsername` | string |
| `postedAt` | string |
| `dealBody` | string |
| `dealImages` | list |
| `dealScore` | integer |
| `discountPercent` | integer |
| `views` | integer |
| `category` | string |
| `store` | string |
| `brand` | string |
| `dealType` | string |
| `getDealUrl` | string |
| `poster` | object |
| `replyCount` | integer |
| `comments` | list |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
