import requests

HEADERS = {"User-Agent": "my-biz-scraper"}


def get_location(text):
    """Return (lat, lon) from 'lat,lon' text or a place name."""
    text = text.strip()

    # 1. Try coordinates like "18.52,73.85"
    try:
        lat_str, lon_str = text.split(",")
        lat, lon = float(lat_str), float(lon_str)
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError("Coordinates out of range")
        return lat, lon
    except ValueError:
        pass  # not coordinates, treat as a place name

    # 2. Look up a place name with Nominatim (OpenStreetMap)
    response = requests.get(
        "https://nominatim.openstreetmap.org/search",
        params={"q": text, "format": "json", "limit": 1},
        headers=HEADERS,
        timeout=20,
    )
    response.raise_for_status()
    results = response.json()

    if not results:
        raise ValueError(f"Place not found: {text}")

    return float(results[0]["lat"]), float(results[0]["lon"])


if __name__ == "__main__":
    print(get_location("Pune"))
    print(get_location("28.61,77.20"))