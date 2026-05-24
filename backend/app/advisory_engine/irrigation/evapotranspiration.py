def estimate_evapotranspiration(
    temperature,
    humidity,
    wind_speed
):

    et = (
        (0.45 * temperature)
        -
        (0.25 * humidity / 10)
        +
        (0.3 * wind_speed)
    )

    return round(
        max(et, 0),
        2
    )