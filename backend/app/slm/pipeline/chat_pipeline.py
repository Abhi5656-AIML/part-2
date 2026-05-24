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

from app.slm.memory.conversation_manager import (
    ConversationManager
)

from app.slm.memory.context_window import (
    ContextWindowBuilder
)

from app.slm.safety.safety_guard import (
    SafetyGuard
)

from app.slm.personalization.farmer_context_builder import (
    FarmerContextBuilder
)

from app.services.weather.weather_service import (
    WeatherService
)

from app.services.crop_stage.crop_stage_engine import (
    CropStageEngine
)

from app.advisory_engine.orchestrator import (
    AdvisoryOrchestrator
)
from app.slm.memory.followup_detector import (
    FollowUpDetector
)

from app.slm.pipeline.advisory_selector import (
    AdvisorySelector
)
from app.slm.memory.memory_extractor import (
    MemoryExtractor
)

from app.slm.memory.semantic_memory import (
    SemanticMemory
)

from app.slm.memory.memory_retriever import (
    MemoryRetriever
)

from app.slm.memory.memory_ranker import (
    MemoryRanker
)

from app.slm.memory.farmer_memory_context import (
    FarmerMemoryContext
)

class ChatPipeline:

    @staticmethod
    def process(
        farmer,
        query,
        language="en"
    ):

        farmer_id = farmer.farmer_id

        ConversationManager.add_message(
            farmer_id,
            "Farmer",
            query
        )
            extracted_memories = (
            MemoryExtractor.extract(query)
        )

        for memory in extracted_memories:

        SemanticMemory.add_memory(

            farmer_id=farmer_id,

            memory_text=
                memory["text"],

            memory_type=
                memory["type"]
        )

        history = (
            ConversationManager.get_history(
                farmer_id
            )
        )

        context_window = (
            ContextWindowBuilder.build(
                history
            )
        )

        farmer_context = (
            FarmerContextBuilder.build(
                farmer
            )
        )

        route = QueryRouter.route(query)

        weather = (
            WeatherService.get_current_weather(
                farmer.latitude,
                farmer.longitude
            )
        )

        crop_stage = (
            CropStageEngine.calculate_stage(
                sowing_date=
                    farmer.sowing_date,

                avg_temperature=
                    weather["temperature"]
            )
        )

        backend_advisory = (
            AdvisoryOrchestrator.generate(
                farmer,
                weather,
                crop_stage
            )
        )

        retrieved_docs = (
            Retriever.retrieve(query)
        )

        selected_advisory = (
    AdvisorySelector.select(
        route["intent"],
        backend_advisory
    )
)

        selected_advisory = (
    AdvisorySelector.select(
        route["intent"],
        backend_advisory
    )
)

is_followup = (
    FollowUpDetector.is_followup(
        query
    )
)

    if is_followup:

        query = (
            f"Follow-up question: {query}"
        )
        retrieved_memories = (
        MemoryRetriever.retrieve(
            farmer_id,
            query
        )
    )

    ranked_memories = (
        MemoryRanker.rank(
            retrieved_memories
        )
    )

    memory_context = (
        FarmerMemoryContext.build(
            ranked_memories
        )
    )

    prompt = PromptBuilder.build(

    query=query,

    intent=route["intent"],

    conversation_context=
        context_window,

    retrieved_docs=
        retrieved_docs,

    backend_advisory=
        selected_advisory
    )

        final_prompt = final_prompt = f"""

{farmer_context}

Farmer Historical Context:
{memory_context}

Conversation History:
{context_window}

{prompt}

Provide:
- personalized advice
- contextual agricultural guidance
- continuity-aware response
"""

        response = (
            ResponseGenerator.generate(
                final_prompt
            )
        )

        safe = SafetyGuard.check(
            response
        )

        if not safe:

            response = (
                "Unable to generate "
                "safe agricultural advice."
            )

        ConversationManager.add_message(
            farmer_id,
            "Assistant",
            response
        )

        if language.lower() == "kn":

            response = (
                Translator.to_kannada(
                    response
                )
            )

        return {

            "intent":
                route["intent"],

            "response":
                response,

            "language":
                language
        }