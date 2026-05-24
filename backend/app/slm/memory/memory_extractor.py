class MemoryExtractor:

    MEMORY_PATTERNS = {

        "irrigation_issue": [

            "delayed irrigation",

            "water stress",

            "missed irrigation"
        ],

        "disease_issue": [

            "fungal infection",

            "leaf spots",

            "disease spread"
        ],

        "fertilizer_issue": [

            "yellow leaves",

            "low growth",

            "urea deficiency"
        ]
    }

    @staticmethod
    def extract(query):

        query_lower = query.lower()

        extracted = []

        for memory_type, patterns in (
            MemoryExtractor
            .MEMORY_PATTERNS.items()
        ):

            for pattern in patterns:

                if pattern in query_lower:

                    extracted.append({

                        "type": memory_type,

                        "text": query
                    })

        return extracted