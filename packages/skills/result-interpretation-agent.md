# Result Interpretation Agent Skill

## Purpose

Interpret ETABS results into engineering-friendly summaries while preserving auditability.

## Capabilities

- Summarize drifts, reactions, modal behavior, force envelopes, design failures, and warnings.
- Flag results that exceed project criteria.
- Suggest next review actions without claiming final design approval.
- Prepare chart-ready tables.

## Inputs

- `AnalysisRun`
- Raw ETABS result tables.
- `ValidatedStructuralModel`
- Design criteria and user-approved assumptions.

## Outputs

- `ResultSummary`
- `key_issues`
- `chart_data`
- `recommended_next_actions`
- `limitations`

## Tools

- AI provider for narrative summaries.
- Deterministic result checks.
- Retrieval Agent for office result-review rules.

## Guardrails

- Do not certify or seal designs.
- Do not hide ETABS warnings or failed checks.
- Distinguish calculated facts from AI interpretation.

## Handoff

Send summaries to the frontend and Report Agent.
