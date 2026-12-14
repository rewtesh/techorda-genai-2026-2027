"""Open-Meteo weather tool exposed over MCP stdio."""
import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from .protocol import serve


def get_json(base, params):
    request = Request(base + "?" + urlencode(params), headers={"User-Agent": "TechOrdaWeatherNews/1.0"})
    with urlopen(request, timeout=10) as response:
        return json.load(response)


def get_weather(city, day="today"):
    places = get_json("https://geocoding-api.open-meteo.com/v1/search", {"name": city, "count": 1, "language": "en"}).get("results") or []
    if not places:
        raise ValueError("City not found: " + city)
    place = places[0]
    forecast = get_json("https://api.open-meteo.com/v1/forecast", {
        "latitude": place["latitude"], "longitude": place["longitude"],
        "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code",
        "timezone": "auto", "forecast_days": 3,
    })
    index = 1 if day == "tomorrow" else 0
    daily = forecast["daily"]
    return {"source": "Open-Meteo", "place": place["name"], "country": place.get("country", ""),
        "timezone": forecast.get("timezone"), "day": daily["time"][index], "current": forecast.get("current", {}),
        "forecast": {key: value[index] for key, value in daily.items() if key != "time"},
        "url": "https://open-meteo.com/"}


if __name__ == "__main__":
    serve("open-meteo-weather", "get_weather", "Current weather and short forecast for a city",
          {"city": {"type": "string"}, "day": {"type": "string", "enum": ["today", "tomorrow"]}},
          ["city"], get_weather)
