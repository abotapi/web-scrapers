# TCG Prices Scraper

Trading card prices from TCGplayer, Cardmarket and Card Kingdom: market, lowest and trend prices; prices per printing; TCGplayer seller listings and price history; Card Kingdom buylist for Magic, Pokémon, Yu-Gi-Oh!, Lorcana, One Piece and 20+ games. Search by card, game and set or paste links.

**[Open TCG Prices Scraper on Apify](https://apify.com/abotapi/tcg-catalog-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo)** to run it without code and export JSON, CSV or Excel.

## Run it from code

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=<your token>   # https://console.apify.com/settings/integrations
python example.py
```

[`example.py`](example.py) starts a small run and prints the results. Or use plain HTTP, which runs and returns the items in one call:

```bash
curl -s -X POST "https://api.apify.com/v2/acts/abotapi~tcg-catalog-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"mode": "search", "keywords": ["charizard"], "sources": ["tcgplayer"], "maxItems": 10, "priceHistoryRange": "quarter", "proxyConfiguration": {"useApifyProxy": true}, "changeScope": "all"}'
```

## Inputs

| Input | Type | What it is |
| --- | --- | --- |
| `mode` | string | Mode |
| `keywords` | array | Search terms |
| `sources` | array | Sources |
| `urls` | array | Links or product ids |
| `games` | array | Games |
| `sets` | array | Sets |
| `conditions` | array | Listing conditions |
| `languages` | array | Listing languages |
| `foilOnly` | boolean | Foil only |
| `inStockOnly` | boolean | In stock only |
| `minPrice` | number | Minimum price |
| `maxPrice` | number | Maximum price |
| `currency` | string | Currency |
| `maxItems` | integer | Max items |
| `includeDetails` | boolean | Include product details and printing p |
| `includeListings` | boolean | Include seller listings |
| `maxListingsPerProduct` | integer | Listings per product |
| `includePriceHistory` | boolean | Include price history |
| `priceHistoryRange` | string | Price history range |
| `proxyConfiguration` | object | Proxy configuration |
| `excludeAlreadyDelivered` | boolean | Skip rows delivered by earlier runs |
| `changeScope` | string | What counts as a change (incremental m |
| `compactUpdates` | boolean | Compact update rows (incremental mode  |
| `expireAfterMissedScans` | integer | Expire after N missed full scans (incr |

`*` required

Full details on the [scraper page](https://apify.com/abotapi/tcg-catalog-scraper?utm_source=github&utm_medium=web-scrapers&utm_campaign=monorepo).

## Sample output

[`sample.json`](sample.json) is **mock data**: the same fields and types as real output, with made-up values.

| Field | Type |
| --- | --- |
| `recordType` | string |
| `offerId` | string |
| `source` | string |
| `sourceLabel` | string |
| `market` | string |
| `sourceProductId` | string |
| `listingId` | null |
| `skuId` | null |
| `game` | string |
| `gameName` | string |
| `name` | string |
| `productType` | string |
| `isSealed` | boolean |
| `setName` | null |
| `setCode` | null |
| `setId` | string |
| `collectorNumber` | null |
| `rarity` | null |
| `printing` | null |
| `foil` | null |
| `finishes` | list |
| `language` | null |
| `condition` | null |
| `price` | float |
| `currency` | string |
| `priceType` | string |
| `marketPrice` | float |
| `lowestPrice` | integer |
| `lowestPriceWithShipping` | null |
| `medianPrice` | null |
| `listedMedianPrice` | null |
| `avgSellPrice` | integer |
| `avgPrice1d` | integer |
| `avgPrice7d` | float |
| `avgPrice30d` | float |
| `priceAsOf` | string |
| `shippingPrice` | null |
| `totalPrice` | null |
| `quantity` | null |
| `totalListings` | null |

---

[← All scrapers](../../README.md)
