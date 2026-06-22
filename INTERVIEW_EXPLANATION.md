# Interview Explanation

## Short project intro

This is a Django weather app. The user enters a city name, and the app shows the current temperature, humidity, wind speed, and weather condition.

## Simple request flow

1. User opens the home page.
2. User enters a city and clicks Search.
3. Django receives the city name in `views.py`.
4. `views.py` calls `get_weather()` from `services.py`.
5. `services.py` calls Open-Meteo APIs.
6. Open-Meteo returns weather data.
7. Django sends that data to `index.html`.
8. The template displays the result.

## File-by-file explanation

`manage.py`

This file runs Django commands like `runserver`.

`weather_project/settings.py`

This file contains project settings, installed apps, templates, database, timezone, and static file setup.

`weather_project/urls.py`

This file connects the main project URL to the weather app URLs.

`weather/urls.py`

This file says that the home page URL should call the `home` view.

`weather/views.py`

This file handles the request. It reads the city name, calls the weather service, handles errors, and sends data to the template.

`weather/services.py`

This file contains the main weather logic. It finds the city latitude and longitude, then gets current weather data.

`weather/templates/weather/index.html`

This file is the HTML page shown to the user.

`weather/static/weather/style.css`

This file contains the page styling.

## Best answer if interviewer asks "Why did you make services.py?"

I separated the API logic from the view. The view should handle request and response, while `services.py` handles weather data. This makes the code cleaner and easier to test.

## Best answer if interviewer asks "Which architecture does Django use?"

Django follows the MVT pattern:

- Model is for database data.
- View contains Python logic.
- Template contains HTML.

In this project, I did not need a model because I am not saving weather data in the database.

## Best answer if interviewer asks "Which API did you use?"

I used Open-Meteo. First I used the Geocoding API to convert the city name into latitude and longitude. Then I used the Forecast API to get current weather for that location.

## Best answer if interviewer asks "How do you handle errors?"

If the city is not found or the weather service is unavailable, I raise a custom `WeatherLookupError`. The view catches that error and shows a friendly message on the page.
