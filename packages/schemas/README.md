# Shared Schemas

This package stores shared JSON schemas and type contracts for structural models, ETABS model plans, agent outputs, and analysis results.

The backend should own the canonical Pydantic models. JSON Schema or generated TypeScript types can be emitted from those models so the frontend and worker use the same contracts.

Current schema files:

- `project-brief.schema.json`
- `agent-handoff.schema.json`
- `knowledge.schema.json`
- `structural-model.schema.json`
- `draft-structural-model.schema.json`
- `validated-structural-model.schema.json`
- `etabs-model-plan.schema.json`
- `analysis-run.schema.json`
- `result-summary.schema.json`
- `viewer-scene.schema.json`
