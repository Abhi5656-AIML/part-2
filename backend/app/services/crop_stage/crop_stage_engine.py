from datetime import date

from app.services.crop_stage.gdd_calculator import (
    estimate_total_gdd
)

from app.services.crop_stage.stage_rules import (
    MAIZE_STAGE_RULES
)

from app.services.crop_stage.stage_validators import (
    validate_stage_transition
)


class CropStageEngine:

    @staticmethod
    def calculate_stage(
        sowing_date,
        avg_temperature,
        previous_stage=None
    ):

        days_after_sowing = (
            date.today() - sowing_date
        ).days

        total_gdd = estimate_total_gdd(
            days_after_sowing,
            avg_temperature
        )

        detected_stage = None

        recommendation = None

        for stage_rule in MAIZE_STAGE_RULES:

            if (
                stage_rule["min_gdd"]
                <= total_gdd
                < stage_rule["max_gdd"]
            ):

                detected_stage = stage_rule["stage"]

                recommendation = (
                    stage_rule["recommendation"]
                )

                break

        if previous_stage:

            valid = validate_stage_transition(
                previous_stage,
                detected_stage
            )

            if not valid:
                detected_stage = previous_stage

        stage_confidence = min(
            95,
            70 + (total_gdd / 100)
        )

        return {
            "current_stage": detected_stage,
            "total_gdd": total_gdd,
            "days_after_sowing": days_after_sowing,
            "stage_confidence": round(
                stage_confidence,
                2
            ),
            "recommendation": recommendation
        }