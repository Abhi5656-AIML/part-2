from datetime import datetime, timedelta

weather_cache = {}

CACHE_DURATION_MINUTES = 30


def get_cached_weather(key):

    if key in weather_cache:

        cached_data = weather_cache[key]

        if datetime.now() < cached_data["expiry"]:
            return cached_data["data"]

    return None


def set_cached_weather(key, data):

    weather_cache[key] = {
        "data": data,
        "expiry": datetime.now() + timedelta(
            minutes=CACHE_DURATION_MINUTES
        )
    }