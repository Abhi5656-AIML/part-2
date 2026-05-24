class DiseaseRiskEngine:

    @staticmethod
    def generate(context):

        humidity = context["humidity"]

        rainfall = context["rainfall_mm"]

        temperature = context["temperature"]

        stage = context["crop_stage"]

        risk_score = 0

        if humidity > 85:
            risk_score += 35

        if rainfall > 10:
            risk_score += 30

        if 22 <= temperature <= 30:
            risk_score += 20

        if stage in [
            "Tasseling",
            "Silking"
        ]:
            risk_score += 15

        if risk_score >= 75:

            return {
                "priority": "HIGH",
                "message":
                    "High fungal disease risk. "
                    "Field scouting recommended."
            }

        if risk_score >= 45:

            return {
                "priority": "MEDIUM",
                "message":
                    "Moderate disease risk detected."
            }

        return {
            "priority": "LOW",
            "message":
                "Disease risk currently low."
        }