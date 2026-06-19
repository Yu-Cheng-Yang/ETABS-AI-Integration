from typing import Any, TypeVar

from pydantic import BaseModel

from app.ai.providers.base import AIRequest
from app.ai.providers.factory import get_ai_provider
from app.ai.services.normalization import normalize_ai_payload_for_task

SchemaModel = TypeVar("SchemaModel", bound=BaseModel)


def generate_structured(
    *,
    task: str,
    messages: list,
    response_model: type[SchemaModel],
    metadata: dict[str, Any] | None = None,
) -> tuple[SchemaModel, dict[str, Any]]:
    provider = get_ai_provider()
    request = AIRequest(
        task=task,
        messages=messages,
        response_schema_name=response_model.__name__,
        response_schema=response_model.model_json_schema(),
        metadata=metadata or {},
    )
    response = provider.generate_structured(request)
    if response.parsed is None:
        raise ValueError(f"AI provider {provider.name} did not return parsed JSON.")

    normalized_payload = normalize_ai_payload_for_task(
        response.parsed,
        task=task,
        metadata=metadata or {},
    )
    parsed = response_model.model_validate(normalized_payload)
    trace = {
        "provider": response.provider,
        "model": response.model,
        "usage": response.usage,
        "raw": response.raw,
    }
    return parsed, trace
