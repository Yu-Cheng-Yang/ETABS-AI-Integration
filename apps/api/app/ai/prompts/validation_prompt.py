from app.ai.providers.base import AIMessage


def build_validation_messages(draft_model: dict, knowledge_context: str) -> list[AIMessage]:
    return [
        AIMessage(
            role="system",
            content=(
                "You are the Validation Agent. Identify schema, consistency, ETABS, "
                "and engineering-intake issues. Separate blocking errors from warnings."
            ),
        ),
        AIMessage(role="system", content=f"Retrieved knowledge:\n{knowledge_context}"),
        AIMessage(role="user", content=f"DraftStructuralModel:\n{draft_model}"),
    ]
