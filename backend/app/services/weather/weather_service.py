import requests

from app.config.settings import settings

from app.services.weather.weather_validators import (
    validate_weather_data
)

from app.services.weather.weather_cache import (
    get_cached_weather,
    set_cached_weather
)

from app.services.weather.rainfall_predictor import (
    irrigation_advisory
)


class WeatherService:

    BASE_URL = (
        "https://api.openweathermap.org/data/2.5/weather"
    )

    @staticmethod
    def get_current_weather(latitude, longitude):

        cache_key = f"{latitude}_{longitude}"

        cached = get_cached_weather(cache_key)

        if cached:
            return cached

        params = {
            "lat": latitude,
            "lon": longitude,
            "appid": settings.OPENWEATHER_API_KEY,
            "units": "metric"
        }

        response = requests.get(
            WeatherService.BASE_URL,
            params=params,
            timeout=10
        )

        if response.status_code != 200:
            raise Exception(
                "Failed to fetch weather data"
            )

        data = response.json()

        validate_weather_data(data)

        rainfall_mm = 0

        if "rain" in data:
            rainfall_mm = data["rain"].get("1h", 0)

        weather_result = {
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "rainfall_mm": rainfall_mm,
            "wind_speed": data["wind"]["speed"],
            "weather_condition": data["weather"][0]["description"],
            "irrigation_recommendation":
                irrigation_advisory(
                    rainfall_mm,
                    data["main"]["humidity"],
                    data["main"]["temp"]
                )
        }

    
        set_cached_weather(
            cache_key,
            weather_result
        )

        return weather_result