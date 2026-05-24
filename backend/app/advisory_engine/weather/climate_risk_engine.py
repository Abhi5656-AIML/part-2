class ClimateRiskEngine:

    @staticmethod
    def generate(context):

        risks = []

        if context["temperature"] > 38:

            risks.append(
                "Heat stress risk."
            )

        if context["rainfall_mm"] > 40:

            risks.append(
                "Waterlogging risk."
            )

        if context["wind_speed"] > 14:

            risks.append(
                "Strong wind damage risk."
            )

        if not risks:

            return {
                "priority": "LOW",
                "message":
                    "No major climate risks."
            }

        return {
            "priority": "HIGH",
            "message": " ".join(risks)
        }