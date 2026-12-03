# Location-Based Business Data Scraper

A Streamlit app that finds local businesses around a location across several
categories (for example gyms, jewellery shops, restaurants) and exports the
results to Excel.

## Features
- Enter a city, address or coordinates (`lat,lon`)
- Search several categories at once (comma-separated)
- Adjustable radius and results per category
- Results table with Business Name, Category, Address, Phone, Website, Rating
- Duplicate removal
- Download results as an Excel (.xlsx) file

## How it works
- `geo.py` converts a city, address or `lat,lon` to coordinates using
  OpenStreetMap Nominatim.
- `serp_places.py` fetches businesses from Google Maps through the SerpAPI
  `google_maps` engine.
- `main.py` removes duplicates and writes CSV/Excel files.
- `app.py` is the Streamlit interface.

## Setup

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # Mac/Linux
   ```
3. Install the dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
4. Get a SerpAPI key at https://serpapi.com and save it in
   `.streamlit/secrets.toml`:
   ```toml
   SERPAPI_API_KEY = "your_key_here"
   ```
   Do not commit this file. You can also set the `SERPAPI_API_KEY`
   environment variable instead.

## Run

```bash
python -m streamlit run app.py
```

Then in the sidebar:
1. Enter a location (for example `Pune` or `18.52,73.85`).
2. Enter categories separated by commas (for example `gym, restaurant`).
3. Choose the radius and the maximum results per category.
4. Click **Search**, then **Download Excel**.

You can also run a quick command-line test with `python main.py`, which writes
`businesses.csv` and `businesses.xlsx`.

## Notes
- Each category in a search uses one SerpAPI search credit.
- Ratings, phone numbers and websites come from Google Maps data and may be
  missing for some businesses.
- On locked-down Windows machines, newer `pandas` versions can be blocked by
  Application Control. `pandas==2.2.3` worked in testing.
- "Current location" detection is not included. Enter a city, address or
  coordinates instead.

## Project structure
```
geo.py            location lookup
serp_places.py    business search (SerpAPI)
main.py           dedupe and CSV/Excel export, command-line test
app.py            Streamlit interface
requirements.txt  dependencies
.streamlit/secrets.toml   API key (not committed)
```