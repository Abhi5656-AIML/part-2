from app.advisory_engine.fertilizer.split_dose_logic import (
    fertilizer_split_logic
)


class FertilizerEngine:

    @staticmethod
    def generate(context):

        stage = context["crop_stage"]

        soil = context["soil_type"]

        recommendation = (
            fertilizer_split_logic(stage)
        )

        if soil == "red soil":

            recommendation += (
                " Zinc sulphate application "
                "recommended."
            )

        return {
            "priority": "HIGH",
            "message": recommendation
        }