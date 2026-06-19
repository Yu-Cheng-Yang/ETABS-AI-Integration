# ETABS AI Project Framework

## 1. Project Vision

Build an AI-assisted structural modeling platform that accepts a user's natural-language building description, converts it into a validated structural model, creates the model in ETABS through the ETABS API, runs analysis/design workflows, and presents engineering results in an interactive web interface.

The project should support a human-in-the-loop workflow. The AI can propose a model, assumptions, load cases, and design parameters, but the engineer should be able to review, edit, approve, and rerun the model before relying on results.

## 2. Target Scope

### Core Capabilities

- Accept natural-language project descriptions from users.
- Extract building geometry, grid systems, stories, materials, sections, loads, load combinations, boundary conditions, and design preferences.
- Validate extracted data against structural engineering rules and ETABS API constraints.
- Generate an ETABS model using Python and the ETABS API.
- Run ETABS analysis and optional design checks.
- Retrieve analysis results, member forces, story drifts, reactions, modal data, and design summaries.
- Present results through a React/Next.js interface with 3D visualization using Three.js.
- Store projects, model versions, prompts, assumptions, analysis runs, and result summaries.
- Use vector storage for retrieval-augmented generation from project standards, code references, office templates, previous models, and ETABS API documentation.

### Out of Initial Scope

- Fully autonomous engineering approval.
- Final sealed structural design documents.
- Support for every ETABS object type in the first version.
- Real-time collaborative editing.
- Full BIM interoperability, unless added in a later phase.

## 3. Technology Stack

### Frontend

- React
- Next.js
- Three.js
- Optional supporting libraries:
  - React Three Fiber for 3D scene management
  - Zustand or Redux Toolkit for client state
  - TanStack Query for API data fetching
  - Tailwind CSS or a component system for UI styling

### Backend

- Python
- FastAPI
- Pydantic for request, response, and domain schemas
- SQLAlchemy or SQLModel for persistence
- Celery, Dramatiq, or RQ for background jobs
- WebSocket or server-sent events for long-running ETABS job progress

### AI Layer

- OpenAI ChatGPT or Anthropic Claude
- Tool/function calling for structured model generation
- Retrieval-augmented generation using Chroma or pgvector
- Prompt and response audit logging
- Guardrails for schema validation, assumption tracking, and engineering review

### Storage

- PostgreSQL for relational project data
- pgvector or Chroma for embeddings and retrieval
- Object storage or filesystem storage for exported ETABS files, reports, screenshots, and generated artifacts

### ETABS Integration

- ETABS API through Python COM automation on Windows
- A dedicated ETABS worker service running on a Windows machine with ETABS installed
- Model creation, analysis execution, result extraction, and export automation

## 4. High-Level System Architecture

```mermaid
flowchart LR
    User["User / Engineer"] --> Frontend["Next.js + React UI"]
    Frontend --> API["FastAPI Backend"]
    API --> AI["AI Orchestration Layer"]
    AI --> Vector["Chroma or pgvector"]
    API --> DB["PostgreSQL"]
    API --> Queue["Job Queue"]
    Queue --> Worker["ETABS Worker Service"]
    Worker --> ETABS["ETABS API"]
    ETABS --> Worker
    Worker --> DB
    Worker --> Files["Model / Report Storage"]
    API --> Frontend
    Frontend --> Viewer["Three.js Model Viewer"]
```

## 5. Main Workflow

1. User creates a project and enters a building description.
2. AI Parsing Agent extracts a structured draft model from the description.
3. Validation Agent checks completeness, unit consistency, engineering assumptions, and ETABS compatibility.
4. User reviews the interpreted model, assumptions, warnings, and editable parameters.
5. Model Generation Agent converts the validated schema into ETABS API operations.
6. ETABS Automation Agent creates the ETABS model through the API.
7. Analysis Agent runs analysis and collects results.
8. Result Interpretation Agent summarizes key findings, flags issues, and prepares charts/tables.
9. Frontend displays the 3D model, result plots, warnings, assumptions, and downloadable artifacts.
10. User edits inputs or assumptions and starts a new model version or analysis run.

## 6. Agent-Based Process Design

Each agent should have a narrow responsibility, typed input/output schemas, audit logs, and clear failure states.

### 6.1 Intake Agent

Purpose:

- Receive user project descriptions.
- Ask clarification questions when the description is incomplete.
- Normalize units, location, design code preferences, and project metadata.

Inputs:

- User text prompt
- Optional uploaded files
- User profile defaults
- Office template defaults

Outputs:

- `ProjectBrief`
- Missing information list
- Initial assumption list

### 6.2 AI Parsing Agent

Purpose:

- Convert the project brief into a structured building model.
- Extract geometry, grids, levels, structural systems, materials, sections, loads, and combinations.

Inputs:

- `ProjectBrief`
- Retrieved standards/templates

Outputs:

- `DraftStructuralModel`
- Confidence score per extracted category
- Ambiguity list

### 6.3 Knowledge Retrieval Agent

Purpose:

- Retrieve relevant standards, company rules, prior examples, ETABS API references, and modeling templates.

Inputs:

- User prompt
- Project metadata
- Current model state

Outputs:

- Ranked retrieval snippets
- Source references
- Suggested defaults

Storage:

- Chroma or pgvector

### 6.4 Validation Agent

Purpose:

- Validate the structured model before ETABS creation.
- Enforce schema correctness, required fields, engineering sanity checks, unit consistency, and API constraints.

Inputs:

- `DraftStructuralModel`
- Design code configuration
- ETABS capability rules

Outputs:

- `ValidatedStructuralModel`
- Errors
- Warnings
- Assumptions requiring user approval

### 6.5 Model Planning Agent

Purpose:

- Convert the validated structural model into an ordered ETABS creation plan.
- Separate high-level model intent from low-level API calls.

Inputs:

- `ValidatedStructuralModel`

Outputs:

- `EtabsModelPlan`
- Ordered operations:
  - initialize model
  - set units
  - define materials
  - define sections
  - create grids/stories
  - create frame/shell objects
  - assign restraints
  - define load patterns
  - assign loads
  - define combinations
  - save model

### 6.6 ETABS Automation Agent

Purpose:

- Execute model creation in ETABS through the ETABS API.
- Manage ETABS process startup, file handling, COM connection, API errors, and retries.

Inputs:

- `EtabsModelPlan`
- Project storage path

Outputs:

- ETABS model file
- Execution log
- API error report
- Created object references

Runtime:

- Windows worker with ETABS installed
- Python COM automation

### 6.7 Analysis Agent

Purpose:

- Run ETABS analysis and optional design workflows.
- Track job progress and extract raw results.

Inputs:

- ETABS model file
- Analysis settings
- Result extraction settings

Outputs:

- `AnalysisRun`
- Raw result tables
- Analysis warnings/errors
- Exported reports

### 6.8 Result Interpretation Agent

Purpose:

- Summarize analysis results in engineering-friendly language.
- Identify failed members, excessive drifts, high reactions, unusual modal behavior, and warnings.

Inputs:

- Raw ETABS results
- Validated structural model
- Design criteria

Outputs:

- `ResultSummary`
- Key issues
- Tables and chart-ready data
- Suggested next actions

### 6.9 Visualization Agent

Purpose:

- Prepare model and result data for the frontend 3D viewer.
- Convert ETABS geometry and analysis results into renderable JSON.

Inputs:

- Model geometry
- Analysis results

Outputs:

- Three.js scene data
- Deformed shape data
- Color maps for forces, utilization, drift, and reactions

### 6.10 Report Agent

Purpose:

- Generate downloadable engineering reports and audit records.

Inputs:

- Project brief
- Model assumptions
- Analysis results
- Result summaries

Outputs:

- PDF or DOCX report
- JSON audit bundle
- Model revision history

## 7. Backend Domain Model Draft

Recommended Pydantic model groups:

- `Project`
- `ProjectBrief`
- `StructuralModel`
- `Story`
- `GridLine`
- `Material`
- `FrameSection`
- `ShellSection`
- `Node`
- `FrameElement`
- `ShellElement`
- `LoadPattern`
- `LoadCase`
- `LoadCombination`
- `BoundaryCondition`
- `EtabsModelPlan`
- `EtabsOperation`
- `AnalysisRun`
- `AnalysisResult`
- `ResultSummary`
- `AgentRun`
- `Assumption`
- `ValidationIssue`

## 8. Database Design Draft

### PostgreSQL Tables

- `users`
- `projects`
- `project_versions`
- `project_briefs`
- `structural_models`
- `model_assumptions`
- `validation_issues`
- `agent_runs`
- `etabs_jobs`
- `analysis_runs`
- `analysis_results`
- `result_summaries`
- `files`
- `chat_messages`
- `retrieval_documents`

### Vector Storage

Use either:

- `pgvector` inside PostgreSQL for simpler deployment and transactional consistency.
- Chroma for a dedicated local vector database during prototyping.

Recommended first choice:

- Start with `pgvector` if PostgreSQL is already required.
- Use Chroma only if rapid experimentation is more important than production simplicity.

## 9. API Design Draft

### Project APIs

- `POST /projects`
- `GET /projects`
- `GET /projects/{project_id}`
- `POST /projects/{project_id}/brief`
- `GET /projects/{project_id}/versions`

### AI and Agent APIs

- `POST /projects/{project_id}/agents/intake`
- `POST /projects/{project_id}/agents/parse`
- `POST /projects/{project_id}/agents/validate`
- `POST /projects/{project_id}/agents/model-plan`
- `GET /projects/{project_id}/agent-runs/{run_id}`

### ETABS APIs

- `POST /projects/{project_id}/etabs/create-model`
- `GET /projects/{project_id}/etabs/jobs/{job_id}`
- `POST /projects/{project_id}/etabs/run-analysis`
- `GET /projects/{project_id}/analysis-runs/{run_id}`
- `GET /projects/{project_id}/analysis-runs/{run_id}/results`

### Visualization APIs

- `GET /projects/{project_id}/viewer/model`
- `GET /projects/{project_id}/viewer/deformed-shape`
- `GET /projects/{project_id}/viewer/result-map`

### Report APIs

- `POST /projects/{project_id}/reports`
- `GET /projects/{project_id}/reports/{report_id}`

## 10. Frontend Application Structure

### Main Pages

- Project dashboard
- Project brief/chat intake page
- Model review and assumptions page
- 3D model viewer page
- ETABS job status page
- Analysis result dashboard
- Report/export page

### Key UI Components

- Prompt input panel
- Clarification question panel
- Assumption review table
- Validation warning/error list
- Model tree
- Three.js structural viewer
- Story drift charts
- Member force diagrams
- Reaction tables
- Load combination selector
- Analysis run timeline
- Report preview/download controls

### Three.js Viewer Features

- Display grids, stories, columns, beams, walls, slabs, supports, and labels.
- Toggle undeformed/deformed shapes.
- Color elements by force, stress, utilization, drift, or design status.
- Select elements to inspect properties and results.
- Filter by story, element type, load case, and load combination.

## 11. ETABS Worker Design

The ETABS worker should be isolated from the main API service because ETABS automation requires a Windows desktop/server environment with ETABS installed.

### Responsibilities

- Start or attach to ETABS.
- Create a new model.
- Apply model operations from `EtabsModelPlan`.
- Save `.edb` files.
- Run analysis.
- Extract results.
- Export screenshots, tables, and reports.
- Return structured status updates.

### Recommended Worker Pattern

- FastAPI backend enqueues ETABS jobs.
- Worker process consumes jobs.
- Worker updates PostgreSQL job status.
- Frontend subscribes to job status using WebSocket or polling.

## 12. Security and Reliability

- Store AI API keys, database credentials, and ETABS paths in environment variables.
- Validate every AI-generated object with Pydantic before execution.
- Do not execute arbitrary Python generated by the AI.
- Use allowlisted ETABS operations only.
- Log all prompts, model changes, assumptions, validation issues, and ETABS API operations.
- Version every generated structural model.
- Require user approval before ETABS model creation and before final report generation.
- Use role-based access control for projects.

## 13. Development Phases

### Phase 1: Foundation

- Create monorepo structure.
- Add Next.js frontend.
- Add FastAPI backend.
- Add PostgreSQL schema.
- Add basic project and prompt storage.
- Define core Pydantic schemas.

### Phase 2: AI Model Extraction

- Implement Intake Agent.
- Implement AI Parsing Agent.
- Add structured output validation.
- Add assumption and clarification workflows.

### Phase 3: ETABS Model Generation

- Implement Model Planning Agent.
- Build ETABS worker prototype.
- Create simple frame model from structured input.
- Save `.edb` model files.

### Phase 4: Analysis and Results

- Run ETABS analysis from worker.
- Extract basic results.
- Store analysis runs and result tables.
- Display results in frontend dashboards.

### Phase 5: 3D Visualization

- Build Three.js model viewer.
- Render model geometry.
- Add selection, filters, and result color maps.
- Add deformed shape visualization.

### Phase 6: Retrieval and Standards

- Add pgvector or Chroma.
- Index ETABS API notes, office standards, and examples.
- Use retrieval in AI Parsing, Validation, and Result Interpretation Agents.

### Phase 7: Reporting and Audit

- Generate engineering summary reports.
- Export model assumptions and result summaries.
- Add full audit trail for prompts, agent runs, validation, and ETABS operations.

### Phase 8: Hardening

- Add authentication and authorization.
- Add regression tests using sample buildings.
- Add worker recovery and retry handling.
- Add deployment documentation.

## 14. Initial Repository Layout

```text
etabs-ai/
  apps/
    web/
      # Next.js, React, Three.js frontend
    api/
      # FastAPI backend
    etabs-worker/
      # Windows ETABS automation worker
  packages/
    schemas/
      # Shared JSON schema / generated TypeScript types
    prompts/
      # Agent prompts and templates
  infra/
    docker/
    migrations/
    scripts/
  docs/
    architecture/
    api/
    etabs/
    agents/
  tests/
    fixtures/
    integration/
```

## 15. Suggested First Milestone

Create a minimal vertical slice:

1. User enters: "Create a 3-story concrete office building, 30 m by 20 m, 5 m grid, 3.5 m story height."
2. AI returns a structured model JSON.
3. Backend validates the model with Pydantic.
4. ETABS worker creates columns, beams, slabs, supports, load patterns, and load combinations.
5. Worker runs analysis.
6. Frontend displays model geometry and a summary of reactions, story drift, and member force envelopes.

This milestone proves the core loop: prompt to structured model, structured model to ETABS, ETABS to analysis results, and results back to the user.

## 16. Key Risks

- ETABS API automation reliability in unattended environments.
- AI hallucination or incomplete structural assumptions.
- Engineering liability if outputs are treated as final design.
- Unit conversion mistakes.
- Complex building descriptions producing ambiguous geometry.
- Performance and file management for large ETABS models.
- Keeping frontend visualization synchronized with ETABS model state.

## 17. Recommended Next Step

After approving this framework, create the initial repository structure and implement Phase 1:

- `apps/web` with Next.js, React, and Three.js dependencies.
- `apps/api` with FastAPI and Pydantic.
- `apps/etabs-worker` with a placeholder ETABS API adapter.
- PostgreSQL migration setup.
- Shared structural model schema.
- A first mock workflow that converts a sample user description into validated model JSON.
