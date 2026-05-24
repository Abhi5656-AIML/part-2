from app.slm.intent.intent_classifier import (
    IntentClassifier
)


class QueryRouter:

    @staticmethod
    def route(query):

        intent = (
            IntentClassifier.classify(
                query
            )
        )

        route_map = {

            "irrigation":
                "ADVISORY_ENGINE",

            "fertilizer":
                "ADVISORY_ENGINE",

            "disease":
                "DISEASE_ENGINE",

            "weather":
                "WEATHER_ENGINE",

            "crop_stage":
                "CROP_STAGE_ENGINE"
        }

        return {
            "intent": intent,
            "target":
                route_map.get(intent)
        }