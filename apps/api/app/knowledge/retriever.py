from app.knowledge.intake_seed import INTAKE_KNOWLEDGE_CHUNKS
from app.schemas.knowledge import KnowledgeChunk, RetrievalQuery, RetrievalResult


def _score_chunk(query_terms: set[str], chunk: KnowledgeChunk) -> float:
    content = chunk.content.lower()
    tag_text = " ".join(chunk.tags).lower()
    metadata_text = " ".join(str(value).lower() for value in chunk.metadata.values())
    searchable = f"{content} {tag_text} {metadata_text}"
    matches = sum(1 for term in query_terms if term in searchable)
    priority_bonus = {
        "project": 0.4,
        "office_standard": 0.3,
        "code_metadata": 0.2,
        "example": 0.1,
        "generic": 0.0,
    }[chunk.priority]
    return matches + priority_bonus


def retrieve_intake_knowledge(query: RetrievalQuery) -> RetrievalResult:
    query_terms = {
        term.strip(".,;:()[]{}").lower()
        for term in query.query.split()
        if len(term.strip(".,;:()[]{}")) >= 3
    }

    candidates = INTAKE_KNOWLEDGE_CHUNKS
    if query.document_types:
        candidates = [chunk for chunk in candidates if chunk.document_type in query.document_types]
    if query.building_type:
        candidates = [
            chunk
            for chunk in candidates
            if chunk.metadata.get("building_type") in (None, "all", query.building_type)
        ]

    scored = []
    for chunk in candidates:
        score = _score_chunk(query_terms, chunk)
        if score > 0:
            chunk_copy = chunk.model_copy(update={"score": score})
            scored.append(chunk_copy)

    scored.sort(key=lambda chunk: chunk.score or 0, reverse=True)
    matches = scored[: query.limit]
    source_references = [match.document_id for match in matches]

    suggested_defaults = {}
    for match in matches:
        if "default_units" in match.metadata:
            suggested_defaults["units"] = match.metadata["default_units"]

    return RetrievalResult(
        query=query,
        matches=matches,
        suggested_defaults=suggested_defaults,
        source_references=source_references,
    )
