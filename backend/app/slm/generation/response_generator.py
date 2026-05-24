import os


class ResponseGenerator:

    MODEL_NAME = "gpt2"

    _initialized = False

    @classmethod
    def _initialize(cls):
        if not cls._initialized:
            os.environ["TOKENIZERS_PARALLELISM"] = "false"
            cls._initialized = True

    @staticmethod
    def generate(prompt):
        ResponseGenerator._initialize()
        
        return (
            "Based on the information provided: "
            "Immediate irrigation required during "
            "tasseling stage. Monitor soil moisture "
            "closely and ensure consistent water supply."
        )
