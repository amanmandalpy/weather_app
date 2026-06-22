# Simple Django Weather App

This is a beginner-friendly weather app made with Python and Django.

The user enters a city name, Django sends the city to a weather service, and the page shows the current temperature, humidity, wind speed, and weather condition.

## How to run

```powershell
cd D:\PYTHON_PROJECTS\weather_app
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

Open this URL in your browser:

```text
http://127.0.0.1:8000/
```

## Project structure

```text
weather_app/
  manage.py
  requirements.txt
  weather_project/
    settings.py
    urls.py
  weather/
    views.py
    services.py
    urls.py
    templates/weather/index.html
    static/weather/style.css
```

## Interview explanation

You can explain the flow like this:

1. The browser opens `/`.
2. `weather_project/urls.py` sends the request to `weather/urls.py`.
3. `weather/urls.py` calls `weather/views.py`.
4. The view reads the city name from the form.
5. The view calls `get_weather()` from `weather/services.py`.
6. The service uses Open-Meteo APIs to find the city location and current weather.
7. The view sends the result to `index.html`.
8. The template displays the weather to the user.

## Why this code is easy to explain

- The view handles only request and response logic.
- The service file handles only weather API logic.
- The template handles only HTML display.
- No API key is needed.
- Error handling is simple: if the city is missing or not found, the user sees a message.

## API used

This app uses the free Open-Meteo APIs:

- Geocoding API: finds latitude and longitude from a city name.
- Forecast API: gets current weather using latitude and longitude.
