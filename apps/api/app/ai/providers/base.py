from typing import Any, Protocol

from pydantic import BaseModel, Field


class AIMessage(BaseModel):
    role: str
    content: str


class AIRequest(BaseModel):
    task: str
    messages: list[AIMessage]
    response_schema_name: str
    response_schema: dict[str, Any]
    temperature: float = 0.0
    metadata: dict[str, Any] = Field(default_factory=dict)


class AIResponse(BaseModel):
    provider: str
    model: str
    content: str
    parsed: dict[str, Any] | None = None
    usage: dict[str, Any] = Field(default_factory=dict)
    raw: dict[str, Any] = Field(default_factory=dict)


class AIProvider(Protocol):
    name: str
    model: str

    def generate_structured(self, request: AIRequest) -> AIResponse:
        """Return a schema-shaped response for a specific agent task."""
