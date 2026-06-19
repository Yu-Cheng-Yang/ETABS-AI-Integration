# Intake Agent Skill

## Purpose

Convert raw user descriptions into a normalized project brief that downstream agents can process.

## Capabilities

- Read natural-language building descriptions.
- Detect project type, structural system, location, units, story count, grid, loading intent, and design code preferences.
- Identify missing or ambiguous information.
- Create a concise assumption list for engineer review.

## Inputs

- User description.
- Optional uploaded notes or sketches.
- User or office defaults.

## Outputs

- `ProjectBrief`
- `missing_information`
- `assumptions`
- `clarification_questions`

## Tools

- AI provider for natural-language normalization.
- Project default settings.
- Retrieval Agent for office templates when available.

## Guardrails

- Do not invent final design criteria without marking them as assumptions.
- Do not proceed silently when geometry, units, or structural system are ambiguous.
- Keep clarification questions short and answerable.

## Handoff

Send `ProjectBrief` to the Parsing Agent.
