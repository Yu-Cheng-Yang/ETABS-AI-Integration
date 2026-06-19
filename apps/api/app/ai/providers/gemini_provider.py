import json
import re
import time

import httpx

from app.ai.providers.base import AIRequest, AIResponse


class GeminiProvider:
    name = "gemini"

    def __init__(self, api_key: str, model: str) -> None:
        self.api_key = api_key
        self.model = model

    def generate_structured(self, request: AIRequest) -> AIResponse:
        if not self.api_key:
            raise RuntimeError("GEMINI_API_KEY is required when AI_PROVIDER=gemini.")

        system_text = "\n\n".join(
            message.content for message in request.messages if message.role == "system"
        )
        user_text = "\n\n".join(
            f"{message.role}: {message.content}"
            for message in request.messages
            if message.role != "system"
        )
        prompt = (
            f"{user_text}\n\n"
            "Return one JSON object only. Do not include markdown fences, commentary, "
            "or the JSON schema itself. Use double quotes for all JSON strings. "
            "Do not put unescaped quotes inside string values.\n"
            f"Response schema name: {request.response_schema_name}\n"
        )

        response = self._post_with_retry(
            payload={
                "system_instruction": {"parts": [{"text": system_text}]},
                "contents": [{"role": "user", "parts": [{"text": prompt}]}],
                "generationConfig": {
                    "temperature": request.temperature,
                    "response_mime_type": "application/json",
                    "maxOutputTokens": 8192,
                },
            }
        )
        raw = response.json()
        content = raw["candidates"][0]["content"]["parts"][0]["text"]
        parsed = _parse_json_content(content)
        return AIResponse(
            provider=self.name,
            model=self.model,
            content=content,
            parsed=parsed,
            usage=raw.get("usageMetadata", {}),
            raw=raw,
        )

    def _post_with_retry(self, payload: dict) -> httpx.Response:
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{self.model}:generateContent"
        )
        last_error = None
        for attempt in range(3):
            response = httpx.post(
                url,
                headers={
                    "x-goog-api-key": self.api_key,
                    "Content-Type": "application/json",
                },
                json=payload,
                timeout=60.0,
            )
            if response.status_code not in {429, 500, 502, 503, 504}:
                response.raise_for_status()
                return response

            last_error = response
            if attempt < 2:
                time.sleep(2**attempt)

        assert last_error is not None
        try:
            error_detail = last_error.json()
        except ValueError:
            error_detail = last_error.text
        raise RuntimeError(
            "Gemini API is temporarily unavailable or rate limited after 3 attempts. "
            f"Status: {last_error.status_code}. Detail: {error_detail}"
        )


def _extract_json(content: str) -> str:
    stripped = content.strip()
    if stripped.startswith("```"):
        match = re.search(r"```(?:json)?\s*(.*?)\s*```", stripped, re.DOTALL)
        if match:
            return match.group(1).strip()
    return stripped


def _parse_json_content(content: str) -> dict:
    extracted = _extract_json(content)
    try:
        return json.loads(extracted)
    except json.JSONDecodeError as exc:
        preview_start = max(0, exc.pos - 300)
        preview_end = min(len(extracted), exc.pos + 300)
        preview = extracted[preview_start:preview_end]
        raise ValueError(
            "Gemini returned invalid JSON. "
            f"{exc.msg} at line {exc.lineno} column {exc.colno}. "
            f"Response preview near error: {preview}"
        ) from exc
