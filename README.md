# ETABS AI

AI-assisted ETABS modeling platform for turning a user's structural description into a validated ETABS model, running analysis, and presenting results through a web interface.

This repository is scaffolded as a monorepo with:

- Frontend: React, Next.js, Three.js
- Backend: FastAPI, Pydantic
- AI layer: OpenAI or Claude provider adapters
- Storage: PostgreSQL plus pgvector, with optional Chroma
- ETABS integration: Python ETABS API worker for Windows

## Folder Structure

```text
etabs-ai/
  apps/
    web/
      Next.js frontend with React and Three.js viewer components.

    api/
      FastAPI backend for projects, agent orchestration, validation, jobs,
      persistence, and frontend-facing APIs.

    etabs-worker/
      Python worker responsible for ETABS API automation. This should run on
      a Windows machine with ETABS installed because ETABS COM automation is
      not a normal Linux container workload.

  packages/
    schemas/
      Shared structural model schemas used to keep frontend, backend, AI, and
      worker contracts aligned.

    prompts/
      Prompt templates for each project agent.

    skills/
      Agent skill contracts: capabilities, inputs, outputs, tools, guardrails,
      and handoff rules for each agent.

  infra/
    docker/
      Database initialization scripts and Docker-specific support files.

    migrations/
      Placeholder for Alembic or SQL migration files.

  docs/
    agents/
      Agent responsibility documents.

    architecture/
      Architecture notes and workflow diagrams.

    etabs/
      ETABS API notes and modeling conventions.

  tests/
    fixtures/
      Sample project descriptions and expected structured models.

    integration/
      End-to-end and service integration tests.

  docker-compose.yml
    Local development services for PostgreSQL, pgvector, Chroma, API, and web.

  .env.example
    Environment variable template.

  Etabs_ai_project.md
    High-level framework document.
```

## Main Workflow

1. User enters a building description in the web app.
2. Backend stores the project brief.
3. Intake Agent normalizes the request and identifies missing information.
4. Parsing Agent converts the description into structured model JSON.
5. Retrieval Agent enriches the process with standards, templates, and prior examples.
6. Validation Agent checks Pydantic schemas, engineering assumptions, and ETABS constraints.
7. Model Planning Agent creates ordered ETABS operations.
8. ETABS Worker creates the model through the ETABS API.
9. Analysis Agent runs ETABS analysis and extracts results.
10. Result Agent summarizes key engineering outcomes.
11. Frontend displays the model and analysis results in tables, charts, and a Three.js viewer.

## Agents

The framework separates responsibilities into focused agents:

- `intake_agent`: Converts raw user input into a normalized project brief.
- `parsing_agent`: Creates structured building/model data from the brief.
- `retrieval_agent`: Finds relevant standards, ETABS notes, and examples.
- `validation_agent`: Validates model data before ETABS execution.
- `model_planning_agent`: Converts validated data into ETABS operations.
- `analysis_agent`: Coordinates analysis execution and result extraction.
- `result_agent`: Summarizes analysis results for the engineer.
- `visualization_agent`: Prepares model/result data for Three.js.
- `report_agent`: Produces reports and audit bundles.

Agent skill definitions live in [packages/skills](D:/project/etabs-ai/packages/skills). These files should be treated as the source of truth for agent capabilities and handoff contracts.

Formal agent handoffs are documented in [docs/agents/agent-handoffs.md](D:/project/etabs-ai/docs/agents/agent-handoffs.md). Shared payload schemas live in [packages/schemas](D:/project/etabs-ai/packages/schemas).

The AI core package is documented in [docs/architecture/ai-core.md](D:/project/etabs-ai/docs/architecture/ai-core.md). Local development defaults to `AI_PROVIDER=mock`; set `AI_PROVIDER=openai`, `AI_PROVIDER=anthropic`, or `AI_PROVIDER=gemini` with the matching API key to use a real model.

Run the AI extraction evals from `apps/api`:

```powershell
python -m app.ai.evals.runner
```

For real AI providers with rate limits, run a smaller eval:

```powershell
python -m app.ai.evals.runner --case simple_concrete_office
```

Save an eval report:

```powershell
python -m app.ai.evals.runner --case simple_concrete_office --save
```

Compare two saved reports:

```powershell
python -m app.ai.evals.compare ..\..\tmp\evals\mock-latest.json ..\..\tmp\evals\gemini-latest.json
```

## Start The Project

You already have Docker installed, so the default project startup uses Docker Compose.

Start the full local stack:

```powershell
docker compose up --build
```

Or use the included PowerShell helper:

```powershell
.\scripts\start.ps1
```

Default local URLs:

- Web app: `http://localhost:3000`
- API: `http://localhost:8000`
- API docs: `http://localhost:8000/docs`
- AI provider diagnostic: `http://localhost:8000/api/ai/provider`
- PostgreSQL: `localhost:5432`
- Chroma: `http://localhost:8001`

The default Docker setup runs the ETABS integration in mock mode. Real ETABS API automation should run from `apps/etabs-worker` on a Windows machine with ETABS installed.

Optional local environment customization:

```powershell
Copy-Item .env.example .env
```

## Test AI Provider In Docker

Make sure `.env` contains the provider you want:

```env
AI_PROVIDER=gemini
GEMINI_API_KEY=your_key
GEMINI_MODEL=gemini-2.5-flash
```

Start Docker:

```powershell
docker compose up --build
```

Check the active provider:

```powershell
Invoke-RestMethod http://localhost:8000/api/ai/provider
```

Expected shape:

```json
{
  "configured_provider": "gemini",
  "effective_provider": "gemini",
  "model": "gemini-2.5-flash",
  "has_api_key": true
}
```

If `effective_provider` is `mock`, Docker did not receive the API key or the provider name is misspelled.

## ETABS Worker Note

The ETABS worker is intentionally scaffolded separately from the normal Docker services. ETABS API automation usually depends on Windows COM automation and a licensed ETABS desktop installation. For real ETABS execution, run `apps/etabs-worker` directly on a Windows machine where ETABS is installed.

In development, the backend can use a mock ETABS adapter until a real ETABS worker is connected.

## Suggested First Milestone

Implement a minimal vertical slice:

1. Submit a text brief from the frontend.
2. Parse it into a structured `StructuralModel`.
3. Validate it with Pydantic.
4. Generate an `EtabsModelPlan`.
5. Return mock geometry to the Three.js viewer.
6. Later replace the mock worker with real ETABS API automation.

The first vertical slice endpoint is:

```text
POST /api/projects/{project_id}/workflows/draft-model
```

It returns `ProjectBrief`, `DraftStructuralModel`, `ValidatedStructuralModel`, `EtabsModelPlan`, agent handoffs, and structured agent run logs.

## Current Status

This repository currently contains the project framework and starter scaffold. Dependencies are declared, but they have not been installed by this setup step.
# ETABS-AI-Integration
