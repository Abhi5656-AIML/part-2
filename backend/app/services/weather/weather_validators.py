def validate_weather_data(data: dict):

    required_keys = [
        "main",
        "weather",
        "wind"
    ]

    for key in required_keys:
        if key not in data:
            raise ValueError(f"Missing weather key: {key}")

    if "temp" not in data["main"]:
        raise ValueError("Temperature missing")

    if "humidity" not in data["main"]:
        raise ValueError("Humidity missing")

    return True