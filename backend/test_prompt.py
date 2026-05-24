from app.slm.rag.prompt_builder import (
    PromptBuilder
)

retrieved_docs = [

    {
        "content":
            "Maize requires irrigation "
            "during tasseling stage."
    }
]

backend_advisory = {

    "irrigation":
        "Critical irrigation required."
}

prompt = PromptBuilder.build(

    query=
        "When should I irrigate?",

    retrieved_docs=
        retrieved_docs,

    backend_advisory=
        backend_advisory
)

print(prompt)