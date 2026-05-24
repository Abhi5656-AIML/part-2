from app.slm.rag.retriever import (
    Retriever
)

Retriever.initialize()

results = Retriever.retrieve(
    "When should maize irrigation be done?"
)

for result in results:

    print("\nSOURCE:")
    print(result["source"])

    print("\nCONTENT:")
    print(result["content"][:500])