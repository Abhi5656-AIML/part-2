from app.slm.intent.intent_classifier import (
    IntentClassifier
)

queries = [

    "When should I irrigate maize?",

    "How much urea should I apply?",

    "Why are leaves turning yellow?",

    "Will it rain tomorrow?"
]

for query in queries:

    intent = (
        IntentClassifier.classify(
            query
        )
    )

    print(f"\nQuery: {query}")

    print(f"Intent: {intent}")