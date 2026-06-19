# AI Core

The AI core is the provider-agnostic layer used by project agents. It keeps prompt building, provider calls, structured output validation, retrieval context, and evaluation separate from individual agent code.

## Package Layout

```text
apps/api/app/ai/
  providers/
    base.py
    factory.py
    mock_provider.py
    openai_provider.py
    anthropic_provider.py
    gemini_provider.py
  prompts/
    intake_prompt.py
    parsing_prompt.py
    validation_prompt.py
  services/
    knowledge_context.py
    structured_generation.py
    evaluation.py
```

## Default Mode

The project defaults to:

```text
AI_PROVIDER=mock
```

Mock mode is deterministic and requires no API key. It lets the agent chain work during local development and testing.

## Real Provider Mode

To use OpenAI:

```text
AI_PROVIDER=openai
OPENAI_API_KEY=...
OPENAI_MODEL=gpt-4.1-mini
```

To use Claude:

```text
AI_PROVIDER=anthropic
ANTHROPIC_API_KEY=...
ANTHROPIC_MODEL=claude-3-5-sonnet-latest
```

To use Gemini:

```text
AI_PROVIDER=gemini
GEMINI_API_KEY=...
GEMINI_MODEL=gemini-3.5-flash
```

If a real provider is selected but no API key is present, the provider factory falls back to mock mode so local development remains usable.

## Structured Generation Flow

1. Agent builds retrieval context using `knowledge_context.py`.
2. Agent builds prompt messages from `apps/api/app/ai/prompts`.
3. Agent calls `generate_structured`.
4. Provider returns JSON.
5. Pydantic validates the output against the target schema.
6. Agent returns the validated payload plus `ai_trace`.

## Current AI-Enabled Agents

- Intake Agent: generates `ProjectBrief`
- Parsing Agent: generates `DraftStructuralModel`

Validation and Model Planning still use deterministic logic and should be AI-assisted only after stronger tests are added.
