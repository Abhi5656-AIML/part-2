def fertilizer_split_logic(crop_stage):

    if crop_stage == "Germination":

        return (
            "Apply basal dose: "
            "Full DAP + Full MOP "
            "+ 1/3 Urea."
        )

    if crop_stage == "Knee High":

        return (
            "Apply second split: "
            "1/3 Urea."
        )

    if crop_stage in [
        "Tasseling",
        "Silking"
    ]:

        return (
            "Apply final split: "
            "Remaining 1/3 Urea."
        )

    return (
        "No major fertilizer application "
        "required currently."
    )