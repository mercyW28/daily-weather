import csv
import json
import os
from urllib.request import urlopen

CITIES = {
    "Lagos": (6.52, 3.38),
    "Abuja": (9.06, 7.49),
    "Manchester": (53.48, -2.24),
}
FILE = "weather.csv"
FIELDS = ["date", "city", "high_c", "low_c"]

saved = set()
if os.path.exists(FILE):
    with open(FILE, newline="", encoding="utf-8") as f:
        saved = {(row["date"], row["city"]) for row in csv.DictReader(f)}

new_rows = []
for city, (lat, lon) in CITIES.items():
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        "&daily=temperature_2m_max,temperature_2m_min"
        "&timezone=auto&forecast_days=1"
    )
    with urlopen(url, timeout=30) as response:
        day = json.load(response)["daily"]

    date = day["time"][0]
    high = day["temperature_2m_max"][0]
    low = day["temperature_2m_min"][0]

    if high is None or low is None:
        raise ValueError(f"Missing temperature for {city}")
    if not -60 <= low <= high <= 60:
        raise ValueError(f"Impossible values for {city}: {low}, {high}")

    if (date, city) not in saved:
        new_rows.append({"date": date, "city": city, "high_c": high, "low_c": low})

write_header = not os.path.exists(FILE)
with open(FILE, "a", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    if write_header:
        writer.writeheader()
    writer.writerows(new_rows)

print(f"Added {len(new_rows)} rows")
