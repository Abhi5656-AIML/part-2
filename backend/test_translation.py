from app.slm.multilingual.translator import (
    Translator
)

text = (
    "Critical irrigation required "
    "during tasseling stage."
)

translated = (
    Translator.to_kannada(text)
)

print(translated)