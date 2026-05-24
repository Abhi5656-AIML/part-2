import numpy as np

from app.slm.memory.semantic_memory import (
    SemanticMemory
)


class MemoryRetriever:

    @staticmethod
    def retrieve(

        farmer_id,

        query,

        top_k=3
    ):

        memories = (
            SemanticMemory
            .get_memories(farmer_id)
        )

        if not memories:

            return []

        query_embedding = (
            SemanticMemory
            .embedding_model
            .encode(query)
        )

        scored_memories = []

        for memory in memories:

            similarity = np.dot(

                query_embedding,

                memory["embedding"]
            )

            scored_memories.append(

                (
                    similarity,
                    memory
                )
            )

        scored_memories.sort(
            reverse=True,
            key=lambda x: x[0]
        )

        return [

            memory

            for _, memory in (
                scored_memories[:top_k]
            )
        ]