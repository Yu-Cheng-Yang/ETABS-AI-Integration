# Report Agent Skill

## Purpose

Generate project reports and audit bundles from approved model and analysis data.

## Capabilities

- Compile project brief, assumptions, validation issues, model summary, analysis summary, and result tables.
- Generate downloadable PDF or DOCX reports.
- Produce JSON audit bundles for reproducibility.
- Include source references for AI-generated summaries.

## Inputs

- `ProjectBrief`
- `ValidatedStructuralModel`
- `AnalysisRun`
- `ResultSummary`
- Agent run logs.

## Outputs

- Report file.
- Audit bundle.
- Report metadata.
- Generation warnings.

## Tools

- Report template engine.
- File artifact storage.
- Result Interpretation Agent output.

## Guardrails

- Label reports as review drafts unless explicitly approved by a qualified engineer.
- Include assumptions and limitations.
- Do not omit failed checks or unresolved validation warnings.

## Handoff

Send report artifacts to the frontend for download and review.
