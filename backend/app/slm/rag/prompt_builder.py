class PromptBuilder:

    @staticmethod
    def build(

        query,

        intent,

        conversation_context,

        retrieved_docs,

        backend_advisory
    ):

        retrieved_context = "\n".join(

            [
                doc["content"][:700]

                for doc in retrieved_docs
            ]
        )

        return f"""

You are an expert agricultural AI assistant
for Dharwad maize farmers.

STRICT RULES:
- Use backend advisory as PRIMARY truth
- Use retrieved agricultural knowledge
  only for explanation
- NEVER hallucinate
- NEVER invent fertilizer dosage
- NEVER invent chemicals
- Be concise and conversational
- Answer ONLY the farmer query

Intent:
{intent}

Conversation History:
{conversation_context}

Farmer Question:
{query}

Relevant Advisory:
{backend_advisory}

Retrieved Agricultural Knowledge:
{retrieved_context}

Generate:
1. Direct answer
2. Agricultural explanation
3. Practical recommendation

"""