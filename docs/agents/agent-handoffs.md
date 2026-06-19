# Agent Handoffs

Agent handoffs define the typed contract between one project step and the next. Each handoff should be auditable and should clearly identify whether the next agent may proceed.

## AgentHandoff Fields

- `handoff_id`: Unique ID for this transition.
- `from_agent`: Agent producing the payload.
- `to_agent`: Agent receiving the payload.
- `payload_type`: Contract name, such as `ProjectBrief` or `EtabsModelPlan`.
- `payload`: Structured payload.
- `status`: One of `ready`, `blocked`, `requires_approval`, or `failed`.
- `warnings`: Non-blocking warnings.
- `approval_required`: Whether the user or engineer must approve before continuing.
- `approval_reason`: Why approval is required.
- `blocking_issues`: Issues that prevent the next step.

## Handoff Map

| From | To | Payload |
| --- | --- | --- |
| Intake Agent | Parsing Agent | `ProjectBrief` |
| Parsing Agent | Validation Agent | `DraftStructuralModel` |
| Validation Agent | Model Planning Agent | `ValidatedStructuralModel` |
| Model Planning Agent | ETABS Automation Agent | `EtabsModelPlan` |
| ETABS Automation Agent | Analysis Agent | ETABS model file, object references, execution log |
| Analysis Agent | Result Interpretation Agent | `AnalysisRun` |
| Analysis Agent | Visualization Agent | `AnalysisRun`, geometry, result tables |
| Result Interpretation Agent | Report Agent | `ResultSummary` |
| Visualization Agent | Frontend | `ViewerScene` |
| Report Agent | Frontend | Report artifact metadata |

## Approval Gates

The following handoffs should usually require approval:

- `ValidatedStructuralModel -> EtabsModelPlan` when assumptions remain unresolved.
- `EtabsModelPlan -> ETABS Automation Agent` before writing or overwriting an ETABS model.
- `ResultSummary -> Report Agent` before generating a report that may be shared outside the review workflow.
