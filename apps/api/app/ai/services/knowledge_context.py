from app.agents.retrieval_agent import run_retrieval_agent


def build_knowledge_context(query: str, agent: str, limit: int = 5) -> dict:
    retrieval = run_retrieval_agent(query=query, agent=agent)
    matches = retrieval.get("matches", [])[:limit]
    lines = []
    for index, match in enumerate(matches, start=1):
        lines.append(
            "\n".join(
                [
                    f"[{index}] type={match.get('document_type')} priority={match.get('priority')}",
                    f"source={match.get('document_id')}",
                    f"content={match.get('content')}",
                ]
            )
        )

    return {
        "context": "\n\n".join(lines),
        "retrieval": retrieval,
        "source_references": retrieval.get("source_references", []),
        "suggested_defaults": retrieval.get("suggested_defaults", {}),
    }
