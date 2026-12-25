# Naver Land Scraper

Scrape Naver Land (land.naver.com) real estate listings from map URLs. Extract property titles, prices, floor areas, addresses, GPS coordinates, property types, transaction types and source links. Ideal for South Korean property research, price comparison and market analysis.

**[Open Naver Land Scraper on Apify](https://apify.com/abotapi/naver-land-listings?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~naver-land-listings/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"searchKeywords": ["잠실"], "startUrls": ["https://new.land.naver.com/complexes?ms=2AM2Zq,3zhF96,16&a=APT:ABYG:JGC&e=RETAIL", "https://new.land.naver.com/complexes?ms=37.5133,127.1028,16&a=APT:ABYG:JGC&e=RETAIL", "https://new.land.naver.com/complexes/111380", "https://new.land.naver.com/complexes/111380?ms=37.5133,127.1028,17&a=APT&e=RETAIL&articleNo=2651481309", "https://new.land.naver.com/article/2651481309", "https://new.land.naver.com/complexes?sk=%EC%9E%A0%EC%8B%A4", "https://fin.land.naver.com/articles/2651481309", "https://m.land.naver.com/article/info/2651481309"], "maxItems": 10, "proxy": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"], "apifyProxyCountry": "KR"}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `searchKeywords` | array | Search keywords |
| `startUrls` | array | Naver Land URLs |
| `locations` | array | Locations (region names) |
| `dealType` | string | Deal type |
| `propertyTypes` | array | Property types |
| `minPrice` | integer | Minimum price (KRW) |
| `maxPrice` | integer | Maximum price (KRW) |
| `minArea` | integer | Minimum area (m2) |
| `maxArea` | integer | Maximum area (m2) |
| `onlyOwners` | boolean | Owner-verified only |
| `tradeTypes` | array | Deal types (multi-select) |
| `monthlyRentMin` | integer | Minimum monthly rent (KRW) |
| `monthlyRentMax` | integer | Maximum monthly rent (KRW) |
| `exclusiveAreaMin` | integer | Minimum exclusive area (m2) |
| `exclusiveAreaMax` | integer | Maximum exclusive area (m2) |
| `minBuildAge` | integer | Minimum building age (years) |
| `maxBuildAge` | integer | Maximum building age (years) |
| `directions` | array | Directions |
| `features` | array | Feature tags |
| `complexIds` | array | Complex numbers |
| `maxItems` | integer | Maximum listings |
| `fetchDetails` | boolean | Fetch listing details |
| `proxy` | object | Connection |
| `excludeAlreadyDelivered` | boolean | Skip listings delivered by earlier run |
| `notifyOnlyChanges` | boolean | Alert on changes only |
| `notificationLimit` | integer | Rows listed per alert |
| `slackWebhookUrl` | string | Slack incoming webhook |
| `discordWebhookUrl` | string | Discord channel webhook |
| `telegramBotToken` | string | Telegram bot token |
| `telegramChatId` | string | Telegram chat ID |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/naver-land-listings?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `listingId` | null |
| `url` | string |
| `detailUrl` | string |
| `buildingName` | null |
| `complexNumber` | string |
| `unit` | null |
| `dealType` | null |
| `dealTypeKo` | null |
| `propertyTypeCode` | string |
| `propertyTypeKo` | string |
| `rentPrice` | null |
| `managementFee` | null |
| `priceChangeStatus` | null |
| `areaExclusive` | null |
| `areaSupply` | null |
| `areaSupplyLabel` | null |
| `totalFloors` | integer |
| `buildYear` | string |
| `city` | string |
| `district` | string |
| `neighbourhood` | string |
| `regionCode` | string |
| `isOwnerVerified` | null |
| `confirmedDate` | null |
| `brokerageName` | null |
| `brokerName` | null |
| `sameAddressCount` | null |
| `photoCount` | null |
| `featureText` | null |
| `isDirectTrade` | null |
| `roomCount` | null |
| `bathRoomCount` | null |
| `parkingCount` | null |
| `parkingPerHousehold` | null |
| `movingInType` | null |
| `movingInNegotiable` | null |
| `priceLabel` | null |
| `salePrice` | null |
| `depositPrice` | null |
| `monthlyRentPrice` | null |

---

[← All scrapers](../../README.md)
