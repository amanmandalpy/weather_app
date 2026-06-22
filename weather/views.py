from django.shortcuts import render

from .services import WeatherLookupError, get_weather


def home(request):
    city = request.GET.get("city", "").strip()
    weather = None
    error = None

    if city:
        try:
            weather = get_weather(city)
        except WeatherLookupError as exc:
            error = str(exc)

    return render(
        request,
        "weather/index.html",
        {
            "city": city,
            "weather": weather,
            "error": error,
        },
    )
