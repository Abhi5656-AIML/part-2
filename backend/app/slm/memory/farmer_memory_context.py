class FarmerMemoryContext:

    @staticmethod
    def build(memories):

        if not memories:

            return (
                "No important farmer "
                "history available."
            )

        context = ""

        for memory in memories:

            context += (
                f"- {memory['text']}\n"
            )

        return context