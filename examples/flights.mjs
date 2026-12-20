// One Google Flights search as JSON with the Google Flights Scraper on Apify.
//   npm install apify-client
//   export APIFY_TOKEN=your_token
//   node examples/flights.mjs
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const run = await client.actor("awalbawal/google-flights-scraper").call({
  origins: ["JFK"],
  destinations: ["LHR"],
  departureDate: "2027-03-10",
  maxResultsPerSearch: 5,
  currency: "USD",
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const f of items) {
  const numbers = (f.legs || []).map((l) => l.flightNumber).join(" + ");
  console.log(`${f.price} ${f.currency} · ${f.airlines.join(", ")} · ${numbers} · ${f.durationMinutes} min · stops: ${f.stops}`);
}
