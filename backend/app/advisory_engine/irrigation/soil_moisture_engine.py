def estimate_soil_moisture(
    soil_type,
    rainfall_mm,
    temperature
):

    moisture_index = 50

    if soil_type == "black soil":
        moisture_index += 25

    elif soil_type == "red soil":
        moisture_index -= 10

    if rainfall_mm > 20:
        moisture_index += 20

    if temperature > 35:
        moisture_index -= 15

    return max(
        min(moisture_index, 100),
        0
    )