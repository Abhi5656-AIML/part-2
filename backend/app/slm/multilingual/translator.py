from deep_translator import GoogleTranslator


class Translator:

    @staticmethod
    def to_kannada(text):

        return GoogleTranslator(
            source="en",
            target="kn"
        ).translate(text)