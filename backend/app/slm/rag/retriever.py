from app.slm.rag.vector_store import (
    VectorStore
)

from app.slm.rag.knowledge_loader import (
    KnowledgeLoader
)


class Retriever:

    store = VectorStore()

    @staticmethod
    def initialize():

        docs = (
            KnowledgeLoader.load_pdfs(
                "knowledge_base/raw_docs/pdfs"
            )
        )

        Retriever.store.add_documents(
            docs
        )

    @staticmethod
    def retrieve(query):

        return (
            Retriever.store.search(query)
        )