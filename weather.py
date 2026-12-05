import requests
import pandas as pd

URL = "https://api.open-meteo.com/v1/forecast"

cities = {
    "Riyadh": (24.8, 46.50),
    "Jeddah": (21.37, 39.17),
    "Dammam": (26.43, 50.10),
}

frames = []
for name, (lat, lon) in cities.items():
    params = {"latitude": lat, "longitude": lon,
              "daily": "temperature_2m_max", "timezone": "auto"}
    try:
        r = requests.get(URL, params=params, timeout=10)
        r.raise_for_status()
        df = pd.DataFrame(r.json()["daily"])
        df["city"] = name
        frames.append(df)
    except requests.RequestException as e:
        print(f"Failed to fetch data for {name}: {e}")

data = pd.concat(frames, ignore_index=True)

print(data)
print("\nAverage max temperature per city:")
print(data.groupby("city")["temperature_2m_max"].mean().round(1))

hottest = data.loc[data["temperature_2m_max"].idxmax()]
print(f"\nHottest day: {hottest['city']} on {hottest['time']} ({hottest['temperature_2m_max']}°C)")