import os
import requests

SERPAPI_URL = "https://serpapi.com/search.json"


def search_places(lat, lon, category="gym", radius_m=3000, limit=20):
    """Return businesses near (lat, lon) from Google Maps via SerpAPI."""
    api_key = os.getenv("SERPAPI_API_KEY")
    if not api_key:
        raise RuntimeError("Set SERPAPI_API_KEY first")

    # zoom controls how wide the map view is; 14 is about 3-5 km
    zoom = 15 if radius_m <= 2500 else 14 if radius_m <= 5000 else 13

    response = requests.get(
        SERPAPI_URL,
        params={
            "engine": "google_maps",
            "type": "search",
            "q": category,
            "ll": f"@{lat},{lon},{zoom}z",
            "api_key": api_key,
        },
        timeout=40,
    )
    response.raise_for_status()
    results = response.json().get("local_results", [])

    places = []
    for r in results[:limit]:
        places.append({
            "name": r.get("title", ""),
            "category": category,
            "address": r.get("address", ""),
            "phone": r.get("phone", ""),
            "website": r.get("website", ""),
            "rating": r.get("rating", ""),
        })
    return places


if __name__ == "__main__":
    from geo import get_location

    lat, lon = get_location("Pune")
    places = search_places(lat, lon, "gym")
    print(len(places))
    for p in places[:5]:
        print(p)