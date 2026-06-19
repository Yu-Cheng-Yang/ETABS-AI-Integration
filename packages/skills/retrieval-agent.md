# Retrieval Agent Skill

## Purpose

Find relevant knowledge to improve AI extraction, validation, modeling, and result interpretation.

## Capabilities

- Search office standards, structural templates, ETABS API notes, prior model examples, and code-reference summaries.
- Rank retrieved context by relevance.
- Return source references for auditability.

## Inputs

- User prompt or model state.
- Project metadata.
- Query intent from another agent.

## Outputs

- `retrieval_matches`
- `source_references`
- `suggested_defaults`
- `retrieval_confidence`

## Tools

- pgvector or Chroma.
- PostgreSQL document metadata.
- Embedding provider.

## Guardrails

- Do not treat retrieved snippets as final engineering authority.
- Include source IDs or filenames for all returned context.
- Prefer project and office standards over generic examples.

## Handoff

Return context to the requesting agent.
