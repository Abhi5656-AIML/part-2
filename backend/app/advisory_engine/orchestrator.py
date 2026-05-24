from app.advisory_engine.context.context_builder import (
    AdvisoryContextBuilder
)

from app.advisory_engine.irrigation.irrigation_engine import (
    IrrigationEngine
)

from app.advisory_engine.fertilizer.fertilizer_engine import (
    FertilizerEngine
)

from app.advisory_engine.disease.disease_risk_engine import (
    DiseaseRiskEngine
)

from app.advisory_engine.weather.climate_risk_engine import (
    ClimateRiskEngine
)

from app.advisory_engine.confidence.confidence_engine import (
    calculate_confidence
)


class AdvisoryOrchestrator:

    @staticmethod
    def generate(
        farmer,
        weather,
        crop_stage_data
    ):

        context = (
            AdvisoryContextBuilder.build(
                farmer,
                weather,
                crop_stage_data
            )
        )

        irrigation = (
            IrrigationEngine.generate(
                context
            )
        )

        fertilizer = (
            FertilizerEngine.generate(
                context
            )
        )

        disease = (
            DiseaseRiskEngine.generate(
                context
            )
        )

        climate = (
            ClimateRiskEngine.generate(
                context
            )
        )

        confidence = (
            calculate_confidence(
                weather_available=True,
                crop_stage_confidence=(
                    crop_stage_data[
                        "stage_confidence"
                    ]
                )
            )
        )

        return {

            "region": "Dharwad",

            "crop_stage":
                crop_stage_data[
                    "current_stage"
                ],

            "irrigation":
                irrigation,

            "fertilizer":
                fertilizer,

            "disease_risk":
                disease,

            "climate_risk":
                climate,

            "confidence_score":
                confidence
        }