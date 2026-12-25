# Lemon8 Scraper

Scrape Lemon8 creator profiles, posts and 37 category feeds by keyword, username or URL. Extract bios, followers, post text, hashtags, images, comments and engagement metrics. Supports optional following lists, bulk URLs and JSON, CSV, Excel or API export.

**[Open Lemon8 Scraper on Apify](https://apify.com/abotapi/lemon8-profile-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~lemon8-profile-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "profiles", "region": "us", "username": "sydneydelreyy", "limit": 10, "dev_dataset_name": "default", "proxy": {"useApifyProxy": true, "apifyProxyCountry": "US"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `region` | string | Region |
| `username` | string | Username |
| `startUrls` | array | Start URLs |
| `categories` | array | Categories (name and ID) |
| `keywords` | array | Keywords |
| `limit` | integer | Post Limit |
| `getDetails` | boolean | Get Detailed Post Data |
| `detailsLimit` | integer | Details Post Limit |
| `commentExpansionTimeout` | integer | Comment Expansion Timeout (seconds) |
| `maxCommentsPerPost` | integer | Max Comments per Post |
| `getFollowing` | boolean | Scrape Following Profiles |
| `followingLimit` | integer | Following Profiles Limit |
| `saveImages` | boolean | Save Images |
| `saveVideos` | boolean | Save Videos |
| `downloadMedia` | boolean | Keep media files (Keyword search) |
| `highQuality` | boolean | High-quality media URLs (Keyword searc |
| `dev_transform_fields` | array | Transform Fields |
| `dev_dataset_name` | string | Custom Dataset Name |
| `dev_dataset_clear` | boolean | Clear Dataset Before Insert |
| `proxy` | object | Proxy Configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |
| `profileUrl` | string | Profile URL |
| `searchTerm` | string | Search term |
| `category` | integer | Category |
| `categoryName` | string | Category name |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/lemon8-profile-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `id` | string |
| `author` | object |
| `title` | string |
| `content` | string |
| `postUrl` | string |
| `imageUrl` | string |
| `statistics` | object |
| `images` | list |
| `isVideo` | boolean |
| `videoData` | null |
| `articleClass` | string |
| `details` | object |
| `allComments` | list |
| `comments` | list |
| `commentStats` | object |
| `groupId` | string |
| `url` | string |
| `likes` | integer |
| `saves` | integer |
| `commentCount` | integer |
| `authorUserId` | string |
| `authorUsername` | string |
| `authorNickname` | string |
| `authorAvatar` | string |
| `authorFollowers` | integer |
| `videoUrl` | string |
| `thumbnailUrl` | string |
| `hashtags` | list |
| `topComments` | list |
| `keyword` | string |
| `category` | null |
| `region` | string |
| `sourceMode` | string |
| `scrapedAt` | string |

---

[← All scrapers](../../README.md)
