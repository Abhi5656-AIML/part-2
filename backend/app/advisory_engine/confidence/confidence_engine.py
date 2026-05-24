def calculate_confidence(
    weather_available,
    crop_stage_confidence
):

    score = 50

    if weather_available:
        score += 25

    score += (
        crop_stage_confidence * 0.2
    )

    return min(round(score, 2), 95)