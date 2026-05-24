import faiss
import numpy as np
import os

from sentence_transformers import (
    SentenceTransformer
)


class VectorStore:

    def __init__(self):
        os.environ["TOKENIZERS_PARALLELISM"] = "false"
        self._model = None
        self.documents = []
        self.index = None

    def _initialize_model(self):
        if self._model is None:
            self._model = (
                SentenceTransformer(
                    "all-MiniLM-L6-v2"
                )
            )
            self.index = faiss.IndexFlatL2(
                384
            )

    @property
    def model(self):
        self._initialize_model()
        return self._model

    def add_documents(self, docs):
        self._initialize_model()

        embeddings = self.model.encode(
            [doc["content"] for doc in docs],
            show_progress_bar=False
        )

        self.index.add(
            np.array(embeddings).astype(
                "float32"
            )
        )

        self.documents.extend(docs)

    def search(
        self,
        query,
        top_k=3
    ):
        self._initialize_model()

        query_embedding = (
            self.model.encode(
                [query],
                show_progress_bar=False
            )
        )

        distances, indices = (
            self.index.search(
                np.array(query_embedding).astype(
                    "float32"
                ),
                top_k
            )
        )

        results = []

        for idx in indices[0]:

            if idx < len(self.documents):

                results.append(
                    self.documents[idx]
                )

        return results
