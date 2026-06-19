# Visualization Agent Skill

## Purpose

Prepare structural model and result data for frontend visualization.

## Capabilities

- Convert model geometry into Three.js-friendly scene data.
- Generate undeformed and deformed shape datasets.
- Create result color maps for forces, utilization, drift, and reactions.
- Provide selectable element metadata.

## Inputs

- `ValidatedStructuralModel`
- ETABS object references.
- Raw analysis results.
- Display settings.

## Outputs

- `ViewerScene`
- `element_metadata`
- `result_color_maps`
- `deformed_shape_frames`

## Tools

- Geometry conversion utilities.
- Three.js data schema.
- Result normalization utilities.

## Guardrails

- Keep visualization data separate from engineering source data.
- Do not alter model geometry to make display easier without recording the transform.
- Preserve element IDs so selections map back to ETABS objects.

## Handoff

Send viewer-ready data to the frontend.
