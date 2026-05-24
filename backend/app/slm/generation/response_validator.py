class ResponseValidator:

    FORBIDDEN_TERMS = [

        "unknown chemical",

        "unsafe dosage"
    ]

    @staticmethod
    def validate(response):

        lower_response = response.lower()

        for term in (
            ResponseValidator
            .FORBIDDEN_TERMS
        ):

            if term in lower_response:

                return False

        return True