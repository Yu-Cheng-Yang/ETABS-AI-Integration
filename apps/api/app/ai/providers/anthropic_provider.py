import json

import httpx

from app.ai.providers.base import AIRequest, AIResponse


class AnthropicProvider:
    name = "anthropic"

    def __init__(self, api_key: str, model: str) -> None:
        self.api_key = api_key
        self.model = model

    def generate_structured(self, request: AIRequest) -> AIResponse:
        if not self.api_key:
            raise RuntimeError("ANTHROPIC_API_KEY is required when AI_PROVIDER=anthropic.")

        system_messages = [message.content for message in request.messages if message.role == "system"]
        user_messages = [message for message in request.messages if message.role != "system"]
        user_content = "\n\n".join(f"{message.role}: {message.content}" for message in user_messages)
        user_content += (
            "\n\nReturn only valid JSON matching this schema name: "
            f"{request.response_schema_name}."
        )

        response = httpx.post(
            "https://api.anthropic.com/v1/messages",
            headers={
                "x-api-key": self.api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json",
            },
            json={
                "model": self.model,
                "max_tokens": 4096,
                "temperature": request.temperature,
                "system": "\n\n".join(system_messages),
                "messages": [{"role": "user", "content": user_content}],
            },
            timeout=60.0,
        )
        response.raise_for_status()
        raw = response.json()
        content = raw["content"][0]["text"]
        return AIResponse(
            provider=self.name,
            model=self.model,
            content=content,
            parsed=json.loads(content),
            usage=raw.get("usage", {}),
            raw=raw,
        )
