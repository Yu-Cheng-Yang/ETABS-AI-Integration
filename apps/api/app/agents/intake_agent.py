from uuid import UUID

from app.ai.prompts.intake_prompt import build_intake_messages
from app.ai.services.knowledge_context import build_knowledge_context
from app.ai.services.structured_generation import generate_structured
from app.schemas.agent_contracts import ProjectBrief


def run_intake_agent(project_id: UUID, description: str) -> dict:
    knowledge = build_knowledge_context(description, agent="intake_agent")
    messages = build_intake_messages(description, knowledge["context"])
    brief, trace = generate_structured(
        task="intake",
        messages=messages,
        response_model=ProjectBrief,
        metadata={
            "project_id": str(project_id),
            "description": description,
            "suggested_defaults": knowledge["suggested_defaults"],
        },
    )
    output = brief.model_dump()
    output["knowledge_references"] = knowledge["source_references"]
    output["ai_trace"] = trace
    return output
