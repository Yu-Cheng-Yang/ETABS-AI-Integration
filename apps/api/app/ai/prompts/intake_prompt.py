from app.ai.providers.base import AIMessage


def build_intake_messages(description: str, knowledge_context: str) -> list[AIMessage]:
    return [
        AIMessage(
            role="system",
            content=(
                "You are the Intake Agent for an AI-assisted ETABS modeling workflow. "
                "Normalize the user's structural project description into ProjectBrief JSON. "
                "Extract building type, plan dimensions, story count, story height, grid spacing, "
                "material system, structural system, lateral system, load information, design code, "
                "location, and analysis intent when present. "
                "Use retrieved knowledge only for intake guidance, defaults, and clarification. "
                "Do not produce final engineering design values."
            ),
        ),
        AIMessage(
            role="system",
            content=f"Retrieved knowledge:\n{knowledge_context}",
        ),
        AIMessage(role="user", content=description),
    ]
