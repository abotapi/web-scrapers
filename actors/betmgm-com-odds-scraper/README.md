# BetMGM Scraper

Scrape BetMGM (betmgm.com) live and upcoming sports betting odds. Extract events, moneylines, spreads, totals, player props, scores and start times. Get decimal and American odds for sportsbook monitoring, market comparison and odds analysis.

**[Open BetMGM Scraper on Apify](https://apify.com/abotapi/betmgm-com-odds-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~betmgm-com-odds-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "sports": ["basketball"], "stage": "all", "state": "NY", "market": "all", "maxPages": 1, "maxItems": 10, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `sports` | array | Sports |
| `regionIds` | array | Region ids |
| `competitionIds` | array | Competition ids |
| `searchTerm` | string | Text filter |
| `stage` | string | Event stage |
| `state` | string | State |
| `market` | string | Market type |
| `mainLinesOnly` | boolean | Main lines only |
| `urls` | array | Event URLs |
| `fetchDetails` | boolean | Fetch all markets |
| `includeResults` | boolean | Final scores of past games |
| `resultsDaysBack` | integer | Results days back |
| `maxPages` | integer | Max pages |
| `maxItems` | integer | Max items |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip rows already delivered by earlier |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/betmgm-com-odds-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordKey` | string |
| `recordType` | string |
| `resultId` | null |
| `venue` | null |
| `neutralSite` | null |
| `eventId` | string |
| `matchId` | string |
| `game_id` | string |
| `event` | string |
| `homeTeam` | string |
| `awayTeam` | string |
| `home_team` | string |
| `away_team` | string |
| `homeTeamId` | integer |
| `awayTeamId` | integer |
| `homeScore` | integer |
| `awayScore` | integer |
| `score` | string |
| `periods` | list |
| `overtime` | null |
| `overtimeScore` | null |
| `result` | null |
| `winner` | null |
| `stats` | object |
| `sport` | string |
| `competition` | string |
| `league` | string |
| `league_name` | string |
| `competitionFull` | string |
| `leagueId` | integer |
| `tournamentId` | integer |
| `tournamentPath` | string |
| `country` | string |
| `state` | string |
| `round` | null |
| `season` | null |
| `seasonType` | null |
| `stage` | string |
| `women` | boolean |
| `youth` | boolean |

---

[← All scrapers](../../README.md)
