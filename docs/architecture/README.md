# Architecture

The project uses a service-oriented monorepo:

- Next.js web app for user workflows and 3D visualization.
- FastAPI backend for orchestration, persistence, validation, and AI provider calls.
- PostgreSQL with pgvector for project data and embeddings.
- Optional Chroma service for local vector experiments.
- Windows ETABS worker for COM-based ETABS automation.

The AI core package is documented in `ai-core.md`.
The AI evaluation workflow is documented in `ai-evals.md`.
