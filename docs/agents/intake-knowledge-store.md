# Intake Agent Knowledge Store

The Intake Agent uses knowledge to normalize user descriptions, ask better clarification questions, and apply project or office defaults. It must not use retrieved knowledge as final engineering approval.

## Knowledge Types

- `intake_template`: required fields and project intake checklists.
- `office_standard`: office-specific defaults and modeling conventions.
- `etabs_modeling_rule`: ETABS setup constraints relevant to intake.
- `design_code_metadata`: design code names, jurisdictions, and required user inputs.
- `example_project`: prior prompts and normalized briefs.
- `terminology_dictionary`: synonyms and mappings from informal language to structured fields.
- `clarification_question_set`: reusable question sets.
- `unit_convention`: unit defaults and conversion notes.

## Storage Design

Use PostgreSQL as the source of truth and pgvector for semantic search.

```text
knowledge_documents
  id
  title
  document_type
  source
  version
  jurisdiction
  discipline
  status
  metadata
  created_at
  updated_at

knowledge_chunks
  id
  document_id
  chunk_index
  content
  agent
  document_type
  priority
  tags
  metadata
  embedding
  created_at
```

## Retrieval Flow

1. Intake Agent receives the user's description.
2. Retrieval Agent builds a query from the description, likely building type, location, structural system, and units.
3. Knowledge store returns relevant chunks for intake templates, terminology, defaults, and examples.
4. Intake Agent produces `ProjectBrief`.
5. `ProjectBrief` includes assumptions, missing information, clarification questions, and knowledge references.

## Ranking Rules

Prefer knowledge in this order:

1. Project-specific settings.
2. Office standards.
3. Jurisdiction or code metadata.
4. Prior examples.
5. Generic terminology.

## Current Implementation

The framework currently includes:

- Pydantic knowledge schemas in `apps/api/app/schemas/knowledge.py`
- In-memory intake seed knowledge in `apps/api/app/knowledge/intake_seed.py`
- A deterministic local retriever in `apps/api/app/knowledge/retriever.py`
- PostgreSQL/pgvector tables in `infra/migrations/001_knowledge_store.sql`

The next implementation step is to load the seed knowledge into PostgreSQL and replace the deterministic retriever with embedding search.
