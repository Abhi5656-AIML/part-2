def irrigation_advisory(
    rainfall_mm: float,
    humidity: int,
    temperature: float
):

    if rainfall_mm >= 20:
        return "Skip irrigation today due to expected rainfall."

    if humidity > 85:
        return (
            "Soil moisture likely sufficient. "
            "Monitor field before irrigation."
        )

    if temperature > 35:
        return (
            "High temperature detected. "
            "Light irrigation recommended."
        )

    return "Normal irrigation schedule can be followed."