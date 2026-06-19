from app.core.config import settings


def get_ai_provider_diagnostics() -> dict:
    provider = settings.ai_provider.lower()
    model = "mock-structural-extractor-v1"
    has_api_key = False

    if provider == "openai":
        model = settings.openai_model
        has_api_key = bool(settings.openai_api_key)
    elif provider in {"anthropic", "claude"}:
        model = settings.anthropic_model
        has_api_key = bool(settings.anthropic_api_key)
    elif provider in {"gemini", "google"}:
        model = settings.gemini_model
        has_api_key = bool(settings.gemini_api_key)

    effective_provider = provider
    if provider != "mock" and not has_api_key:
        effective_provider = "mock"
        model = "mock-structural-extractor-v1"

    return {
        "configured_provider": provider,
        "effective_provider": effective_provider,
        "model": model,
        "has_api_key": has_api_key,
        "vector_store": settings.vector_store,
        "etabs_worker_mode": settings.etabs_worker_mode,
    }
