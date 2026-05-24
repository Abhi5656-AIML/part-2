from app.slm.rag.knowledge_loader import (
    KnowledgeLoader
)

docs = KnowledgeLoader.load_pdfs(
    "app/knowledge_base/raw_docs/pdfs"
)

print(docs[0]["content"][:1000])