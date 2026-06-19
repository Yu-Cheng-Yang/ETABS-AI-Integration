from app.ai.prompts.parsing_prompt import build_parsing_messages
from app.ai.services.knowledge_context import build_knowledge_context
from app.ai.services.structured_generation import generate_structured
from app.schemas.structural_model import DraftStructuralModel


def run_parsing_agent(brief: dict) -> dict:
    knowledge = build_knowledge_context(
        brief.get("description", ""),
        agent="intake_agent",
    )
    messages = build_parsing_messages(brief, knowledge["context"])
    draft, trace = generate_structured(
        task="parse_structural_model",
        messages=messages,
        response_model=DraftStructuralModel,
        metadata={"brief": brief},
    )
    output = draft.model_dump()
    output["ai_trace"] = trace
    return output
