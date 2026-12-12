# python-weather-app
Shows live weather and a short forecast for any city, using the free Open-Meteo API (no account needed).
## Files
- `weather_app.py`: text version that runs in the console
- `weather_gui.py`: window version built with Tkinter, with weather descriptions and a multi-day forecast
## How to run
1. Install Python 3.
2. Install the requests library: `pip install requests`
3. Run one of these in a terminal:
   python weather_app.py
   python weather_gui.py
## What I learned
- Getting live data from an API with `requests`
- Reading JSON data (dictionaries and lists)
- Handling errors with try/except (no internet, city not found)
- Building a window with Tkinter
