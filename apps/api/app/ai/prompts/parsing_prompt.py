from app.ai.providers.base import AIMessage


def build_parsing_messages(brief: dict, knowledge_context: str) -> list[AIMessage]:
    return [
        AIMessage(
            role="system",
            content=(
                "You are the Parsing Agent for an AI-assisted ETABS modeling workflow. "
                "Convert ProjectBrief into DraftStructuralModel JSON. Include confidence, "
                "ambiguities, missing information, and assumptions. Include stories, grid, "
                "materials, frame sections, load patterns, load cases, load combinations, "
                "slab system, supports, design criteria, and modeling scope when available. "
                "Do not generate Python code."
            ),
        ),
        AIMessage(role="system", content=f"Retrieved knowledge:\n{knowledge_context}"),
        AIMessage(role="user", content=f"ProjectBrief:\n{brief}"),
    ]
