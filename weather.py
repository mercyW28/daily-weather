import json
from urllib.request import urlopen

# Lagos. Change these numbers for another city.
url = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=6.52&longitude=3.38"
    "&daily=temperature_2m_max,temperature_2m_min"
    "&timezone=auto&forecast_days=1"
)

with urlopen(url, timeout=30) as response:
    day = json.load(response)["daily"]

line = (
    f"{day['time'][0]}: high {day['temperature_2m_max'][0]}°C, "
    f"low {day['temperature_2m_min'][0]}°C\n"
)

with open("weather_log.txt", "a", encoding="utf-8") as file:
    file.write(line)

print(line)
