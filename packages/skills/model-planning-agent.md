# Model Planning Agent Skill

## Purpose

Convert a validated structural model into an ordered ETABS operation plan.

## Capabilities

- Plan ETABS model setup operations.
- Order dependencies correctly, such as units before materials and materials before sections.
- Produce allowlisted ETABS operations only.
- Create object naming conventions for traceability.

## Inputs

- `ValidatedStructuralModel`
- ETABS capability registry.
- Project file settings.

## Outputs

- `EtabsModelPlan`
- `operation_sequence`
- `object_name_map`
- `planning_warnings`

## Tools

- Shared ETABS operation schema.
- ETABS API mapping references.

## Guardrails

- Do not produce arbitrary Python code.
- Use only allowlisted ETABS operations.
- Keep operations deterministic and replayable.

## Handoff

Send `EtabsModelPlan` to the ETABS Automation Agent.
