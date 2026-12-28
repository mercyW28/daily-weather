import csv
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE weather (date TEXT, city TEXT, high_c REAL, low_c REAL)")

with open("weather.csv", newline="", encoding="utf-8") as f:
    db.executemany(
        "INSERT INTO weather VALUES (:date, :city, :high_c, :low_c)",
        csv.DictReader(f),
    )

query = """
SELECT date, city, high_c
FROM weather
ORDER BY date DESC, high_c DESC
"""

for row in db.execute(query):
    print(row)
