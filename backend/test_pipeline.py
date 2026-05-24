from app.slm.intent.query_router import (
    QueryRouter
)

from app.slm.rag.retriever import (
    Retriever
)

from app.slm.rag.prompt_builder import (
    PromptBuilder
)

from app.slm.generation.response_generator import (
    ResponseGenerator
)

from app.slm.multilingual.translator import (
    Translator
)

Retriever.initialize()

query = (
    "When should I irrigate maize?"
)

route = QueryRouter.route(query)

print("\nROUTE:")
print(route)

retrieved_docs = (
    Retriever.retrieve(query)
)

backend_advisory = {

    "irrigation":
        "Immediate irrigation required "
        "during tasseling stage."
}

prompt = PromptBuilder.build(
    query,
    retrieved_docs,
    backend_advisory
)

response = (
    ResponseGenerator.generate(
        prompt
    )
)

print("\nENGLISH RESPONSE:")
print(response)

kannada = (
    Translator.to_kannada(response)
)

print("\nKANNADA RESPONSE:")
print(kannada)