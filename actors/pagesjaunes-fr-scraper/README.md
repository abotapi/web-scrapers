# PagesJaunes Scraper

Scrape PagesJaunes.fr (French Yellow Pages) business listings across France. Extract business names, addresses, phone numbers, contact details, ratings, customer reviews, opening hours, payment methods and category hierarchies. Ideal for lead generation, local SEO and market research.

**[Open PagesJaunes Scraper on Apify](https://apify.com/abotapi/pagesjaunes-fr-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~pagesjaunes-fr-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "searchTerms": "plombier", "location": "Paris", "maxPages": 1, "maxListings": 10, "maxReviews": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` * | string | Mode |
| `searchTerms` | string | Search Terms (quoiqui) |
| `location` | string | Location (ou) |
| `urls` | array | PagesJaunes URLs |
| `minRating` | integer | Minimum rating |
| `minReviewCount` | integer | Minimum review count |
| `hasWebsite` | boolean | Only with a website |
| `hasPhone` | boolean | Only with a phone number |
| `maxPages` | integer | Maximum Pages |
| `maxListings` | integer | Max listings total |
| `scrapeDetails` | boolean | Scrape Detail Pages |
| `maxReviews` | integer | Max reviews per business |
| `proxy` | object | Proxy Configuration |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/pagesjaunes-fr-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `clientId` | string |
| `name` | string |
| `detailUrl` | string |
| `activities` | list |
| `address` | string |
| `rating` | float |
| `reviewCount` | integer |
| `phone` | string |
| `description` | string |
| `paymentAccepted` | string |
| `businessType` | string |
| `fullAddress` | object |
| `openingHours` | list |
| `imageUrl` | string |
| `reviews` | list |
| `breadcrumb` | list |
| `services` | list |
| `products` | list |
| `website` | string |
| `photos` | list |
| `siret` | string |
| `nafCode` | string |
| `establishmentType` | string |
| `siren` | string |
| `legalForm` | string |
| `companyCreationDate` | string |
| `searchTerms` | string |
| `searchLocation` | string |
| `detailFetched` | boolean |

---

[← All scrapers](../../README.md)
