# DCInside Scraper

Scrape DCInside (디시인사이드) posts across Korean community galleries. Search by keyword, browse gallery feeds, real-time best (실시간 베스트) and popular posts (개념글). Extract full post text, images, votes and threaded comments. No login required.

**[Open DCInside Scraper on Apify](https://apify.com/abotapi/careforkids-com-au-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~careforkids-com-au-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "keywords": ["아이폰"], "sortBy": "latest", "searchIn": "search_subject_memo", "maxPosts": 10, "maxPages": 1, "proxyConfiguration": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `keywords` | array | Search keywords (Search mode) |
| `sortBy` | string | Keyword results order (Search mode) |
| `searchInGalleries` | boolean | Search keywords inside the galleries ( |
| `searchIn` | string | Where to look inside galleries (with t |
| `galleryLinks` | array | Gallery links, ids or Korean names (UR |
| `postUrls` | array | Post links (URL mode) |
| `recommendedOnly` | boolean | Only popular posts in galleries (개념글) |
| `maxPosts` | integer | Max posts (whole run) |
| `maxPages` | integer | Max pages per scope (0  no limit) |
| `startDate` | string | From date |
| `endDate` | string | To date |
| `minViews` | integer | Min views |
| `minUpvotes` | integer | Min upvotes |
| `includeComments` | boolean | Include comments |
| `maxCommentsPerPost` | integer | Comments per post |
| `includePostDetails` | boolean | Full post text and counts |
| `proxyConfiguration` | object | Proxy configuration |
| `expireAfterMissedScans` | integer | Scans before a missing post counts as  |
| `compactUpdates` | boolean | Compact updated rows (incremental mode |
| `excludeAlreadyDelivered` | boolean | Exclude posts delivered in previous ru |
| `notifyOnlyChanges` | boolean | Alert on new rows only |
| `notificationLimit` | integer | Alert cap per run |
| `slackWebhookUrl` | string | Slack webhook URL |
| `discordWebhookUrl` | string | Discord webhook URL |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/careforkids-com-au-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordId` | string |
| `postUrl` | string |
| `galleryId` | string |
| `galleryName` | string |
| `galleryType` | string |
| `postNo` | integer |
| `title` | string |
| `snippet` | string |
| `dateRaw` | string |
| `source` | string |
| `searchKeyword` | string |
| `author` | string |
| `date` | string |
| `views` | integer |
| `upvotes` | integer |
| `upvotesByFixedNicks` | integer |
| `downvotes` | integer |
| `commentCount` | integer |
| `imageCount` | integer |
| `videoCount` | integer |
| `text` | string |
| `detailFetched` | boolean |
| `comments` | list |
| `commentsFetched` | integer |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
