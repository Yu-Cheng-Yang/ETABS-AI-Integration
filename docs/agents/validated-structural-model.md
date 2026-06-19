# ValidatedStructuralModel

`ValidatedStructuralModel` is the Validation Agent output. It wraps a schema-valid `StructuralModel` with validation status, issues, approval gates, and audit metadata.

It is the required handoff object before `EtabsModelPlan` creation.

## Relationship To Other Models

- `DraftStructuralModel`: AI-generated parser output, may contain ambiguities.
- `StructuralModel`: Core structural data payload.
- `ValidatedStructuralModel`: Checked model plus validation results.
- `EtabsModelPlan`: ETABS execution plan generated from the validated model.

## Fields

- `validated_model_id`: Unique ID for this validation result.
- `project_id`: Project that owns the model.
- `model_version_id`: Version ID created by validation.
- `source_draft_id`: Draft model ID used as source.
- `model`: Validated `StructuralModel` payload.
- `status`: One of `valid`, `valid_with_warnings`, `invalid`, or `requires_engineer_approval`.
- `valid`: Boolean flag showing whether blocking errors are absent.
- `issues`: All validation issues.
- `errors`: Blocking or error-level issues.
- `warnings`: Non-blocking issues.
- `assumptions_approved`: Assumptions already approved by the engineer.
- `assumptions_requiring_approval`: Assumptions that must be reviewed before ETABS execution.
- `validation_summary`: Human-readable summary.
- `checked_rules`: Rules applied during validation.

## Planning Rule

The Model Planning Agent should create an `EtabsModelPlan` only when:

- `valid` is `true`
- `errors` is empty
- Required engineer approvals have been captured or explicitly deferred to a plan approval gate
