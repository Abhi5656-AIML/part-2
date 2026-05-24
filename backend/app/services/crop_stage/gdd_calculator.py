from datetime import date


BASE_TEMP = 10


def calculate_daily_gdd(
    max_temp: float,
    min_temp: float
):

    avg_temp = (
        max_temp + min_temp
    ) / 2

    gdd = avg_temp - BASE_TEMP

    return max(gdd, 0)


def estimate_total_gdd(
    days_after_sowing: int,
    avg_temp: float
):

    daily_gdd = max(
        avg_temp - BASE_TEMP,
        0
    )

    return round(
        daily_gdd * days_after_sowing,
        2
    )