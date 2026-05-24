class FollowUpDetector:

    FOLLOWUP_PATTERNS = [

        "what happens",

        "why",

        "if i delay",

        "then what",

        "after that",

        "what if",

        "can i skip",

        "is it harmful"
    ]

    @staticmethod
    def is_followup(query):

        query = query.lower()

        return any(

            pattern in query

            for pattern in (
                FollowUpDetector
                .FOLLOWUP_PATTERNS
            )
        )