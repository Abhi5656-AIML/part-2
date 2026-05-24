def validate_stage_transition(
    previous_stage: str,
    current_stage: str
):

    valid_order = [
        "Germination",
        "Emergence",
        "Vegetative",
        "Knee High",
        "Tasseling",
        "Silking",
        "Grain Filling",
        "Maturity"
    ]

    previous_index = valid_order.index(
        previous_stage
    )

    current_index = valid_order.index(
        current_stage
    )

    if current_index < previous_index:
        return False

    return True