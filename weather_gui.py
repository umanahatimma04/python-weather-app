import tkinter as tk
import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Fog",
    51: "Light drizzle",
    53: "Drizzle",
    55: "Heavy drizzle",
    61: "Light rain",
    63: "Rain",
    65: "Heavy rain",
    71: "Light snow",
    73: "Snow",
    75: "Heavy snow",
    80: "Rain showers",
    81: "Rain showers",
    82: "Heavy showers",
    95: "Thunderstorm",
    96: "Thunderstorm with hail",
    99: "Thunderstorm with hail",
}


def describe(code):
    return WEATHER_CODES.get(code, "Unknown")


def get_weather(city):
    geo = requests.get(GEO_URL, params={"name": city, "count": 1},
                       timeout=10).json()

    if "results" not in geo:
        return None

    place = geo["results"][0]
    data = requests.get(WEATHER_URL, params={
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "current_weather": True,
        "daily": "weathercode,temperature_2m_max,temperature_2m_min",
        "timezone": "auto",
        "forecast_days": 5,
    }, timeout=10).json()

    return place["name"], place.get("country", ""), data


def search(event=None):
    city = city_entry.get().strip()

    if city == "":
        result_label.config(text="Please type a city name")
        return

    result_label.config(text="Loading...")
    window.update()

    try:
        result = get_weather(city)
    except requests.exceptions.RequestException:
        result_label.config(text="Could not connect.\nCheck your internet.")
        return

    if result is None:
        result_label.config(text="City not found")
        return

    name, country, data = result
    current = data["current_weather"]
    daily = data["daily"]

    text = f"{name}, {country}\n"
    text += f"{describe(current['weathercode'])}\n"
    text += f"Now: {current['temperature']} \u00b0C\n"
    text += f"Wind: {current['windspeed']} km/h\n\n"
    text += "Next 5 days:\n"

    for day, code, high, low in zip(daily["time"],
                                    daily["weathercode"],
                                    daily["temperature_2m_max"],
                                    daily["temperature_2m_min"]):
        text += f"{day}: {describe(code)}, {low} to {high} \u00b0C\n"

    result_label.config(text=text)


window = tk.Tk()
window.title("My Weather App")
window.geometry("420x480")

title_label = tk.Label(window, text="Weather App", font=("Arial", 18, "bold"))
title_label.pack(pady=10)

city_entry = tk.Entry(window, font=("Arial", 14), justify="center")
city_entry.pack(pady=5)
city_entry.focus()
city_entry.bind("<Return>", search)

tk.Button(window, text="Get Weather", font=("Arial", 12),
          command=search).pack(pady=8)

result_label = tk.Label(window, text="Type a city above", font=("Arial", 12))
result_label.pack(pady=10)

window.mainloop()
