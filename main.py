import csv
from openpyxl import Workbook
from openpyxl.styles import Font

from geo import get_location
from serp_places import search_places

COLUMNS = ["name", "category", "address", "phone", "website", "rating"]
HEADERS = ["Business Name", "Category", "Address", "Phone", "Website", "Rating"]


def dedupe(places):
    """Remove duplicates with the same name and address."""
    seen, out = set(), []
    for p in places:
        key = (p["name"].lower().strip(), p["address"].lower().strip())
        if key not in seen:
            seen.add(key)
            out.append(p)
    return out


def save_csv(places, path):
    # utf-8-sig so Excel shows non-English characters correctly
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(HEADERS)
        for p in places:
            writer.writerow([p[c] for c in COLUMNS])


def save_excel(places, path):
    wb = Workbook()
    ws = wb.active
    ws.title = "All"
    ws.append(HEADERS)
    for cell in ws[1]:
        cell.font = Font(bold=True)
    for p in places:
        ws.append([p[c] for c in COLUMNS])
    for col, width in zip("ABCDEF", [35, 15, 55, 18, 40, 8]):
        ws.column_dimensions[col].width = width
    ws.freeze_panes = "A2"
    wb.save(path)


def run(location_text, categories, radius_m=3000, limit=20):
    lat, lon = get_location(location_text)
    print(f"Location: {lat}, {lon}")

    all_places = []
    for cat in categories:
        print(f"Searching {cat}...")
        try:
            found = search_places(lat, lon, cat, radius_m, limit)
            print(f"  found {len(found)}")
            all_places.extend(found)
        except Exception as e:
            print(f"  failed: {e}")  # one bad category should not stop the rest

    all_places = dedupe(all_places)
    save_csv(all_places, "businesses.csv")
    save_excel(all_places, "businesses.xlsx")
    print(f"Saved {len(all_places)} businesses to businesses.csv and businesses.xlsx")


if __name__ == "__main__":
    run("Pune", ["gym", "jewellery shop", "restaurant"])