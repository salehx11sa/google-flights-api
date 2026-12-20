"""Find the cheapest day to fly in a date range with the Google Flights Scraper on Apify.

    pip install apify-client
    export APIFY_TOKEN=your_token
    python examples/cheapest_day.py
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "origins": ["RUH", "JED"],
    "destinations": ["DXB"],
    "departureDate": "2027-03-01",
    "departureDateTo": "2027-03-07",  # scan every day of the first week of March
    "maxResultsPerSearch": 1,         # only the cheapest flight per day
    "currency": "USD",
}

run = client.actor("awalbawal/google-flights-scraper").call(run_input=run_input)


def field(obj, camel, snake):
    """apify-client 1.x/2.x returns a dict, 3.x returns an object."""
    return obj[camel] if isinstance(obj, dict) else getattr(obj, snake)


dataset_id = field(run, "defaultDatasetId", "default_dataset_id")
store_id = field(run, "defaultKeyValueStoreId", "default_key_value_store_id")

flights = list(client.dataset(dataset_id).iterate_items())
flights.sort(key=lambda f: f["price"])

for f in flights:
    print(f'{f["departureTime"][:10]}  {f["departureAirport"]}→{f["arrivalAirport"]}  '
          f'{f["price"]} {f["currency"]}  {", ".join(f["airlines"])}  stops: {f["stops"]}')

# Failed searches (if any) are listed with their reason in the run's SUMMARY record
record = client.key_value_store(store_id).get_record("SUMMARY")
summary = field(record, "value", "value") if record else {}
failed = [s for s in (summary or {}).get("bySearchCheapestFirst", []) if s.get("status") not in ("ok", "no_flights")]
for s in failed:
    print("not answered:", s)
