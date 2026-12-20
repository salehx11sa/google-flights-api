# Google Flights API (unofficial) — flight prices & cheapest dates as JSON

Google Flights has no public API (QPX Express shut down in 2018), and home-made scrapers keep breaking when Google changes its page or starts showing bot-check pages.

This repo shows how to get Google Flights results as **clean JSON** from **Python, Node.js or plain `curl`** using the hosted [Google Flights Scraper](https://apify.com/awalbawal/google-flights-scraper) on Apify. It handles proxies and retries for you, and failed searches are reported, never returned as an empty success.

- Any route, one-way or round trip, any currency
- Several origins × several destinations in one run
- **Scan a date range** (up to 90 days) and get every day ranked **cheapest first**
- Per flight: price, airlines, **flight numbers, aircraft, legroom, layovers, CO2**, local times, stops, Google's "Best" flag and a link to the same search
- Pay per result: **$1 per 1,000 flights** (a 90-day scan with one flight per day costs about $0.09)

## Quick start

1. Create a free Apify account and copy your API token from **Settings → API & Integrations**.
2. `export APIFY_TOKEN=your_token`
3. Run one of the examples below.

### curl — one request, flights back as JSON

```bash
curl -s -X POST \
  "https://api.apify.com/v2/acts/awalbawal~google-flights-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"origins":["JFK"],"destinations":["LHR"],"departureDate":"2027-03-10","maxResultsPerSearch":5}'
```

### Python — find the cheapest day to fly

```bash
pip install apify-client
python examples/cheapest_day.py
```

[`examples/cheapest_day.py`](examples/cheapest_day.py) scans one week, then prints the cheapest flight for each day, cheapest first.

### Node.js

```bash
npm install apify-client
node examples/flights.mjs
```

[`examples/flights.mjs`](examples/flights.mjs) runs one search and prints each flight with its flight numbers and stops.

## Input

| Field | Example | Notes |
|---|---|---|
| `origins` | `["RUH","JED"]` | 3-letter airport codes (required) |
| `destinations` | `["DXB"]` | 3-letter airport codes (required) |
| `departureDate` | `"2027-03-01"` | required |
| `departureDateTo` | `"2027-03-07"` | optional: scan every day up to this date (max 90 days) |
| `returnDate` | `"2027-03-10"` | optional: round trip; with a scan, the trip length stays the same |
| `adults`, `children` | `1`, `0` | |
| `cabinClass` | `"economy"` | |
| `maxStops` | `"any"` | |
| `currency` | `"USD"` | |
| `maxResultsPerSearch` | `0` | `0` = all flights Google shows; `1` = only the cheapest per day |

## Output (one row per flight)

| Field | Example |
|---|---|
| `price`, `currency`, `priceType` | `372`, `SAR`, `one_way` (or `round_trip_total`) |
| `airlines`, `airlineCode` | `["Saudia"]`, `SV` |
| `departureAirport` → `arrivalAirport` | `RUH` → `DXB` |
| `departureTime`, `arrivalTime` (local) | `2027-01-20T02:30`, `2027-01-20T05:25` |
| `durationMinutes`, `stops` | `175`, `0` |
| `legs[]` | flight number, aircraft, legroom, codeshares, times per leg |
| `layovers[]` | airport, city, minutes |
| `co2Kg`, `typicalCo2Kg` | `608`, `490` |
| `isBest` | `true` for Google's "Best" flights |
| `googleFlightsUrl` | link to the same search on Google Flights |

Each run also writes a **`SUMMARY`** record to its key-value store: one line per search with its cheapest price and airline, sorted cheapest first, plus any failed searches with the reason.

## A real run

Riyadh → Dubai, one-way, every day from 1 Feb to 1 May 2027, one flight per day, in EUR: 90 days searched in about 5½ minutes. The cheapest day was €90 and the most expensive €178, so the same trip cost €88 less on the right day. Total cost: $0.08.

## Notes

- Prices are live snapshots of what Google Flights shows at run time, not bookings.
- Times are the airport's local time.
- Round-trip prices are the total for the trip; the rows list the outbound flights.

More guides: [How to find the cheapest day to fly with a Google Flights scraper](https://dev.to/saleh_sa/how-to-find-the-cheapest-day-to-fly-with-a-google-flights-scraper-json-any-route-4g2o)

## License

MIT for the example code in this repo. The scraper itself runs on Apify under its own terms.
