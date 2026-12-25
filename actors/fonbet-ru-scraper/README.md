# Fonbet Scraper

Scrape Fonbet (fonbet.ru) sports betting events by sport, tournament, team or URL. Extract odds across all markets, live scores, match clocks, teams, start times, promotions and sub-events including halves, corners and cards.

**[Open Fonbet Scraper on Apify](https://apify.com/abotapi/fonbet-ru-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~fonbet-ru-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "sports": ["football"], "eventStatus": "all", "language": "ru", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `sports` | array | Sports |
| `tournaments` | array | Tournaments |
| `searchTerms` | array | Team or event keywords |
| `eventStatus` | string | Live or pre-match |
| `startsWithinHours` | integer | Starting within (hours) |
| `onlyTopEvents` | boolean | Top events only |
| `language` | string | Language |
| `urls` | array | Page URLs |
| `fetchDetails` | boolean | Fetch full market detail |
| `includeResults` | boolean | Final scores of past games |
| `resultsDaysBack` | integer | Results days back |
| `includeSettlement` | boolean | Settle bets from the final score |
| `maxPages` | integer | Max pages per run |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `expireAfterMissedScans` | integer | Expire after missed scans |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/fonbet-ru-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `rowId` | string |
| `recordType` | string |
| `eventId` | integer |
| `url` | string |
| `title` | string |
| `sportName` | string |
| `tournamentName` | string |
| `startTimeIso` | string |
| `isLive` | boolean |
| `oddsCount` | integer |
| `subEventCount` | integer |
| `sport` | object |
| `tournament` | object |
| `event` | object |
| `live` | object |
| `odds` | list |
| `subEvents` | list |
| `publicPromos` | list |
| `scrapedAt` | string |
| `changeType` | null |
| `changedFields` | null |
| `firstSeenAt` | null |
| `lastSeenAt` | null |
| `expiredAt` | null |

---

[← All scrapers](../../README.md)
