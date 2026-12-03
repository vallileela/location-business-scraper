import io
import os

import streamlit as st

from geo import get_location
from main import dedupe, save_excel
from serp_places import search_places

def get_api_key():
    try:
        return st.secrets["SERPAPI_API_KEY"]
    except Exception:
        return os.getenv("SERPAPI_API_KEY", "")

st.set_page_config(page_title="Local Business Scraper", layout="wide")
st.title("Local Business Scraper")

with st.sidebar:
    st.header("Search")
    location = st.text_input("City")
    categories_text = st.text_input("Categories ")
    radius_km = st.slider("Radius (km)", 1, 20, 3)
    limit = st.slider("Max results per category", 5, 40, 10)
    run = st.button("Search", type="primary")

if run:
    key = get_api_key()
    if not key:
        st.error("API key not configured. Add SERPAPI_API_KEY to .streamlit/secrets.toml")
        st.stop()
    os.environ["SERPAPI_API_KEY"] = key
    if not location.strip():
        st.error("Enter a location.")
        st.stop()
    categories = [c.strip() for c in categories_text.split(",") if c.strip()]
    if not categories:
        st.error("Enter at least one category.")
        st.stop()
    try:
        lat, lon = get_location(location)
    except Exception as e:
        st.error(f"Could not find that location: {e}")
        st.stop()

    results = []
    with st.status("Searching...", expanded=True) as status:
        for cat in categories:
            st.write(f"Searching {cat}...")
            try:
                found = search_places(lat, lon, cat, radius_km * 1000, limit)
                st.write(f"  found {len(found)}")
                results.extend(found)
            except Exception as e:
                st.write(f"  failed: {e}")
        status.update(label="Done", state="complete")
    st.session_state["results"] = dedupe(results)

results = st.session_state.get("results")
if results:
    st.subheader(f"{len(results)} businesses")
    st.dataframe(results, use_container_width=True, hide_index=True)
    buf = io.BytesIO()
    save_excel(results, buf)
    st.download_button(
        "Download Excel",
        buf.getvalue(),
        "businesses.xlsx",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )

if not st.session_state.get("results"):
    st.info("Use the sidebar to enter a location and categories, then click Search.")