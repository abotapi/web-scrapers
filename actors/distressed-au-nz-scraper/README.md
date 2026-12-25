# Distressed Property Scraper

Scrape distressed property and mortgagee sale listings across Australia and New Zealand. Extract property details, prices, locations and listing information. Supports NZ mortgagee-sale flags, AU keyword filtering, detail enrichment, resume and incremental change tracking.

**[Open Distressed Property Scraper on Apify](https://apify.com/abotapi/distressed-au-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~distressed-au-nz-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "country": ["nz"], "auListingType": "buy", "maxItems": 10, "maxPages": 1, "proxy": {"useApifyProxy": true}}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `country` | array | Country lanes |
| `urls` | array | URLs |
| `nzRegion` | string | NZ Region (optional) |
| `nzListingType` | string | NZ Listing pool (optional) |
| `auState` | string | AU State (optional) |
| `auListingType` | string | AU Listing type |
| `auPropertyType` | string | AU Property type (optional) |
| `auBedroomsMin` | integer | AU Min bedrooms (optional) |
| `auBedroomsMax` | integer | AU Max bedrooms (optional) |
| `auPriceMin` | integer | AU Min price AUD (optional) |
| `auPriceMax` | integer | AU Max price AUD (optional) |
| `auExcludes` | array | AU Exclude words (optional) |
| `bathroomsMin` | integer | Min bathrooms (optional) |
| `carSpacesMin` | integer | Min car spaces (optional) |
| `nzBedroomsMin` | integer | NZ Min bedrooms (optional) |
| `nzBedroomsMax` | integer | NZ Max bedrooms (optional) |
| `nzPriceMin` | integer | NZ Min price NZD (optional) |
| `nzPriceMax` | integer | NZ Max price NZD (optional) |
| `includeKeywords` | array | Include keywords (optional) |
| `excludeKeywords` | array | Exclude keywords (optional) |
| `excludeUnderContract` | boolean | Exclude under contract / sold |
| `excludeAuctions` | boolean | Exclude auctions |
| `fetchDetails` | boolean | Fetch detail pages |
| `maxItems` | integer | Max items |
| `maxPages` | integer | Max pages per search (0  unlimited) |
| `proxy` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip listings already delivered |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/distressed-au-nz-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordId` | string |
| `country` | string |
| `source` | string |
| `title` | string |
| `distressType` | string |
| `url` | string |
| `portalId` | string |
| `publishedAt` | string |
| `location` | object |
| `valueText` | string |
| `status` | string |
| `parties` | list |
| `description` | string |
| `attachments` | list |
| `details` | object |
| `raw` | object |
| `listingId` | string |
| `propertyType` | string |
| `bedrooms` | integer |
| `bathrooms` | integer |
| `carSpaces` | integer |
| `address` | string |
| `suburb` | string |
| `state` | string |
| `latitude` | float |
| `longitude` | float |
| `postcode` | string |
| `landSize` | string |
| `priceDisplay` | string |
| `images` | list |
| `agents` | list |
| `agencyName` | string |
| `agencyPhone` | string |
| `inspections` | list |

---

[← All scrapers](../../README.md)
