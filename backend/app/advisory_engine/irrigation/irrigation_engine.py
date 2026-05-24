from app.advisory_engine.irrigation.soil_moisture_engine import (
    estimate_soil_moisture
)

from app.advisory_engine.irrigation.evapotranspiration import (
    estimate_evapotranspiration
)


class IrrigationEngine:

    @staticmethod
    def generate(context):

        soil_moisture = (
            estimate_soil_moisture(
                context["soil_type"],
                context["rainfall_mm"],
                context["temperature"]
            )
        )

        evapotranspiration = (
            estimate_evapotranspiration(
                context["temperature"],
                context["humidity"],
                context["wind_speed"]
            )
        )

        crop_stage = (
            context["crop_stage"]
        )

        critical_stages = [
            "Tasseling",
            "Silking",
            "Grain Filling"
        ]

        if context["rainfall_mm"] >= 25:

            return {
                "priority": "HIGH",
                "message":
                    "Sufficient rainfall detected. "
                    "Avoid irrigation to prevent "
                    "waterlogging."
            }

        if (
            crop_stage in critical_stages
            and soil_moisture < 45
        ):

            return {
                "priority": "CRITICAL",
                "message":
                    "Critical reproductive stage "
                    "with low soil moisture. "
                    "Immediate irrigation recommended."
            }

        if evapotranspiration > 12:

            return {
                "priority": "HIGH",
                "message":
                    "High evapotranspiration detected. "
                    "Increase irrigation frequency."
            }

        return {
            "priority": "NORMAL",
            "message":
                "Maintain standard irrigation schedule."
        }