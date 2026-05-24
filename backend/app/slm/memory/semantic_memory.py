from sentence_transformers import (
    SentenceTransformer
)

import numpy as np


class SemanticMemory:

    memory_store = {}

    embedding_model = (
        SentenceTransformer(
            "all-MiniLM-L6-v2"
        )
    )

    @staticmethod
    def add_memory(

        farmer_id,

        memory_text,

        memory_type
    ):

        embedding = (
            SemanticMemory
            .embedding_model
            .encode(memory_text)
        )

        if farmer_id not in (
            SemanticMemory.memory_store
        ):

            SemanticMemory.memory_store[
                farmer_id
            ] = []

        SemanticMemory.memory_store[
            farmer_id
        ].append({

            "text": memory_text,

            "type": memory_type,

            "embedding": embedding
        })

    @staticmethod
    def get_memories(farmer_id):

        return (
            SemanticMemory
            .memory_store
            .get(farmer_id, [])
        )