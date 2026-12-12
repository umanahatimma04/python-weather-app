import requests
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
def get_weather(city):
    geo = requests.get(GEO_URL, params={"name": city, "count": 1},
                       timeout=10).json()
    if "results" not in geo:
        return None
    place = geo["results"][0]
    data = requests.get(WEATHER_URL, params={
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "current_weather": True
        }, timeout=10).json()
    return place["name"], data["current_weather"]
while True:
    city = input("\nEnter a city (or type quit): ")
    if city.lower() == "quit":
        print("Goodbye!")
        break
    if city == "":
        
        print("Please type a city name")
        continue
    try:
        result = get_weather(city)
    except requests.exceptions.RequestsException:
        print("Could not connect. Check your internet and try again.")
        continue
    if result is None:
        print("City not found")
        continue
    name, current = result
    print("Weather in", name)
    print("Temperature:", current["temperature"], "\u00b0C")
    print("Wind speed:", current["windspeed"], "km/h")