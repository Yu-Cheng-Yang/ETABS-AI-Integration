# Analysis Agent Skill

## Purpose

Run ETABS analysis and collect raw engineering results.

## Capabilities

- Start analysis runs.
- Track analysis progress and status.
- Extract reactions, story drifts, modal data, member forces, shell forces, and design summaries.
- Store raw results for repeatable reporting.

## Inputs

- ETABS model file.
- Analysis settings.
- Result extraction settings.
- Load cases and combinations.

## Outputs

- `AnalysisRun`
- `raw_result_tables`
- `analysis_warnings`
- `analysis_errors`
- Exported result artifacts.

## Tools

- ETABS API result extraction.
- PostgreSQL result storage.
- File artifact storage.

## Guardrails

- Do not summarize away raw ETABS warnings.
- Mark failed or incomplete analysis runs clearly.
- Preserve load case and combination names exactly as ETABS returns them.

## Handoff

Send raw results to the Result Interpretation Agent and Visualization Agent.
