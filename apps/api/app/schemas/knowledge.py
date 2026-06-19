from typing import Any, Literal
from uuid import uuid4

from pydantic import BaseModel, Field


KnowledgeDocumentType = Literal[
    "intake_template",
    "office_standard",
    "etabs_modeling_rule",
    "design_code_metadata",
    "example_project",
    "terminology_dictionary",
    "clarification_question_set",
    "unit_convention",
]

KnowledgePriority = Literal["project", "office_standard", "code_metadata", "example", "generic"]


class KnowledgeDocument(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    title: str
    document_type: KnowledgeDocumentType
    source: str
    version: str = "0.1.0"
    jurisdiction: str | None = None
    discipline: str = "structural"
    status: Literal["draft", "active", "archived"] = "active"
    metadata: dict[str, Any] = Field(default_factory=dict)


class KnowledgeChunk(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    document_id: str
    chunk_index: int
    content: str
    agent: str = "intake_agent"
    document_type: KnowledgeDocumentType
    priority: KnowledgePriority = "generic"
    tags: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
    score: float | None = None


class RetrievalQuery(BaseModel):
    query: str
    agent: str = "intake_agent"
    document_types: list[KnowledgeDocumentType] = Field(default_factory=list)
    jurisdiction: str | None = None
    building_type: str | None = None
    limit: int = 5


class RetrievalResult(BaseModel):
    query: RetrievalQuery
    matches: list[KnowledgeChunk] = Field(default_factory=list)
    suggested_defaults: dict[str, Any] = Field(default_factory=dict)
    source_references: list[str] = Field(default_factory=list)
