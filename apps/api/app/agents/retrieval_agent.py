from app.knowledge.retriever import retrieve_intake_knowledge
from app.schemas.knowledge import RetrievalQuery


def run_retrieval_agent(query: str, agent: str = "intake_agent") -> dict:
    retrieval_query = RetrievalQuery(query=query, agent=agent)
    if agent == "intake_agent":
        return retrieve_intake_knowledge(retrieval_query).model_dump()

    return {
        "query": retrieval_query.model_dump(),
        "matches": [],
        "suggested_defaults": {},
        "source_references": [],
        "note": "Only intake knowledge retrieval is seeded in the current framework.",
    }
