class SafetyGuard:

    BLOCKED_TERMS = [

        "unsafe pesticide",

        "random chemical",

        "unverified dosage"
    ]

    @staticmethod
    def check(response):

        lower = response.lower()

        for term in (
            SafetyGuard.BLOCKED_TERMS
        ):

            if term in lower:

                return False

        return True