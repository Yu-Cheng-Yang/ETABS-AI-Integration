import json

import httpx

from app.ai.providers.base import AIRequest, AIResponse


class OpenAIProvider:
    name = "openai"

    def __init__(self, api_key: str, model: str) -> None:
        self.api_key = api_key
        self.model = model

    def generate_structured(self, request: AIRequest) -> AIResponse:
        if not self.api_key:
            raise RuntimeError("OPENAI_API_KEY is required when AI_PROVIDER=openai.")

        messages = [
            {"role": message.role, "content": message.content}
            for message in request.messages
        ]
        messages.append(
            {
                "role": "system",
                "content": (
                    "Return only valid JSON matching the requested schema. "
                    f"Schema name: {request.response_schema_name}."
                ),
            }
        )

        response = httpx.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": self.model,
                "messages": messages,
                "temperature": request.temperature,
                "response_format": {"type": "json_object"},
            },
            timeout=60.0,
        )
        response.raise_for_status()
        raw = response.json()
        content = raw["choices"][0]["message"]["content"]
        return AIResponse(
            provider=self.name,
            model=self.model,
            content=content,
            parsed=json.loads(content),
            usage=raw.get("usage", {}),
            raw=raw,
        )
