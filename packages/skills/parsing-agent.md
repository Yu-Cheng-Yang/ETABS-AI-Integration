# Parsing Agent Skill

## Purpose

Convert a normalized project brief into structured model data.

## Capabilities

- Extract stories, grids, bay spacing, material systems, preliminary sections, loads, supports, and load combinations.
- Convert prose into schema-valid JSON.
- Track confidence by model category.
- Preserve assumptions from the Intake Agent.

## Inputs

- `ProjectBrief`
- Retrieved templates and standards.
- User-approved assumptions.

## Outputs

- `DraftStructuralModel`
- `confidence_by_category`
- `ambiguities`
- `assumptions`

## Tools

- AI provider structured output.
- Shared structural model schema.
- Retrieval Agent for templates and examples.

## Guardrails

- Output must conform to the shared model schema.
- Mark inferred values as assumptions.
- Do not include unsupported ETABS object types in the first version unless the schema supports them.

## Handoff

Send `DraftStructuralModel` to the Validation Agent.
