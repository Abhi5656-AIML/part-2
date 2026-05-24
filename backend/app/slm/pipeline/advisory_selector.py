class AdvisorySelector:

    @staticmethod
    def select(
        intent,
        advisory
    ):

        mapping = {

            "irrigation_timing":
                advisory.get(
                    "irrigation"
                ),

            "irrigation_consequence":
                advisory.get(
                    "irrigation"
                ),

            "fertilizer_timing":
                advisory.get(
                    "fertilizer"
                ),

            "disease":
                advisory.get(
                    "disease_risk"
                ),

            "weather":
                advisory.get(
                    "climate_risk"
                )
        }

        return mapping.get(
            intent,
            advisory
        )