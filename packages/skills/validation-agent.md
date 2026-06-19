# Validation Agent Skill

## Purpose

Validate structured model data before ETABS model generation.

## Capabilities

- Validate Pydantic schema compliance.
- Check units, missing fields, invalid dimensions, duplicate names, and incomplete load definitions.
- Run preliminary engineering sanity checks.
- Separate blocking errors from warnings.

## Inputs

- `DraftStructuralModel`
- Design code configuration.
- ETABS capability rules.
- User-approved assumptions.

## Outputs

- `ValidatedStructuralModel`
- `errors`
- `warnings`
- `assumptions_requiring_approval`
- `validation_status`

## Tools

- Pydantic schemas.
- ETABS operation capability registry.
- Retrieval Agent for office validation rules.

## Guardrails

- Do not allow invalid model data to reach the ETABS Automation Agent.
- Do not auto-approve assumptions requiring engineer judgment.
- Clearly classify issues as blocking or non-blocking.

## Handoff

Send `ValidatedStructuralModel` to the Model Planning Agent.
