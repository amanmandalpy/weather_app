import json
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen


class WeatherLookupError(Exception):
    """Raised when weather data cannot be loaded for the user."""


WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Cloudy",
    45: "Fog",
    48: "Rime fog",
    51: "Light drizzle",
    53: "Drizzle",
    55: "Heavy drizzle",
    61: "Light rain",
    63: "Rain",
    65: "Heavy rain",
    71: "Light snow",
    73: "Snow",
    75: "Heavy snow",
    80: "Light showers",
    81: "Showers",
    82: "Heavy showers",
    95: "Thunderstorm",
}


def get_json(url, params):
    full_url = f"{url}?{urlencode(params)}"

    try:
        with urlopen(full_url, timeout=10) as response:
            return json.loads(response.read().decode("utf-8"))
    except (URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise WeatherLookupError("Weather service is not available right now.") from exc


def find_city(city_name):
    data = get_json(
        "https://geocoding-api.open-meteo.com/v1/search",
        {
            "name": city_name,
            "count": 5,
            "language": "en",
            "format": "json",
        },
    )

    results = data.get("results", [])
    if not results:
        raise WeatherLookupError("City not found. Please try another city name.")

    for city in results:
        if city.get("country") == "India":
            return {
                "name": city["name"],
                "country": city.get("country", ""),
                "latitude": city["latitude"],
                "longitude": city["longitude"],
            }
    city = results[0]
    return {
        "name": city["name"],
        "country": city.get("country", ""),
        "latitude": city["latitude"],
        "longitude": city["longitude"],
    }

def get_weather(city_name):
    city = find_city(city_name)

    data = get_json(
        "https://api.open-meteo.com/v1/forecast",
        {
            "latitude": city["latitude"],
            "longitude": city["longitude"],
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
            "forecast_days": 1,
            "timezone": "auto",
        },
    )

    current = data.get("current")
    if not current:
        raise WeatherLookupError("Weather data was not found for this city.")

    weather_code = current.get("weather_code")

    return {
        "city": city["name"],
        "country": city["country"],
        "temperature": current.get("temperature_2m"),
        "humidity": current.get("relative_humidity_2m"),
        "wind_speed": current.get("wind_speed_10m"),
        "condition": WEATHER_CODES.get(weather_code, "Weather update"),
    }
