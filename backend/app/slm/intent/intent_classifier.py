class IntentClassifier:

    INTENT_PATTERNS = {

        "irrigation_timing": [

            "when irrigate",

            "when should i irrigate",

            "watering time",

            "irrigation schedule"
        ],

        "irrigation_consequence": [

            "delay irrigation",

            "skip irrigation",

            "what happens if",

            "water stress"
        ],

        "fertilizer_timing": [

            "when apply urea",

            "fertilizer timing",

            "apply dap",

            "fertilizer schedule"
        ],

        "disease": [

            "disease",

            "spots",

            "yellow leaves",

            "fungus"
        ],

        "weather": [

            "rain",

            "weather",

            "temperature",

            "humidity"
        ],

        "crop_stage": [

            "growth stage",

            "tasseling",

            "silking"
        ]
    }

    @staticmethod
    def classify(query):

        query = query.lower()

        best_intent = "general"

        best_score = 0

        for intent, patterns in (
            IntentClassifier
            .INTENT_PATTERNS.items()
        ):

            score = sum(

                pattern in query

                for pattern in patterns
            )

            if score > best_score:

                best_score = score

                best_intent = intent

        return best_intent