from app.ai.providers.anthropic_provider import AnthropicProvider
from app.ai.providers.gemini_provider import GeminiProvider
from app.ai.providers.mock_provider import MockAIProvider
from app.ai.providers.openai_provider import OpenAIProvider
from app.core.config import settings


def get_ai_provider():
    provider = settings.ai_provider.lower()
    if provider == "openai":
        if not settings.openai_api_key:
            return MockAIProvider()
        return OpenAIProvider(
            api_key=settings.openai_api_key,
            model=settings.openai_model,
        )
    if provider in {"anthropic", "claude"}:
        if not settings.anthropic_api_key:
            return MockAIProvider()
        return AnthropicProvider(
            api_key=settings.anthropic_api_key,
            model=settings.anthropic_model,
        )
    if provider in {"gemini", "google"}:
        if not settings.gemini_api_key:
            return MockAIProvider()
        return GeminiProvider(
            api_key=settings.gemini_api_key,
            model=settings.gemini_model,
        )
    if provider == "mock":
        return MockAIProvider()
    raise ValueError(f"Unsupported AI provider: {settings.ai_provider}")
