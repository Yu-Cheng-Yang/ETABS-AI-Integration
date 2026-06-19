# EtabsModelPlan

`EtabsModelPlan` is the execution contract between the validated structural model and the ETABS automation worker.

The AI layer must not generate arbitrary Python or ETABS API code. Instead, the Model Planning Agent produces an `EtabsModelPlan`: an ordered list of allowlisted operations that the ETABS worker knows how to execute safely.

## Top-Level Fields

- `plan_id`: Unique ID for this execution plan.
- `project_id`: Project that owns the plan.
- `model_version_id`: Validated model version used to create the plan.
- `units`: ETABS working units, such as `kN-m`.
- `target_etabs_version`: Optional target ETABS version.
- `source_model_hash`: Optional hash of the validated source model for auditability.
- `assumptions`: Assumptions inherited from intake, parsing, and validation.
- `warnings`: Non-blocking planning warnings.
- `required_approvals`: Approval gates before execution.
- `operations`: Ordered ETABS operations.

## Operation Fields

- `id`: Stable operation ID, unique inside the plan.
- `operation`: Allowlisted operation name.
- `phase`: Workflow phase, such as `setup`, `definitions`, `geometry`, or `loads`.
- `parameters`: Operation-specific payload.
- `depends_on`: Prior operation IDs that must complete first.
- `creates`: Object names or references created by this operation.
- `description`: Human-readable operation purpose.
- `rollback_hint`: Optional note for cleanup or recovery.

## Example

```json
{
  "plan_id": "plan-001",
  "project_id": "project-001",
  "model_version_id": "version-001",
  "units": "kN-m",
  "target_etabs_version": "ETABS 22",
  "source_model_hash": null,
  "assumptions": ["Use preliminary concrete frame defaults."],
  "warnings": [],
  "required_approvals": ["engineer_review_before_etabs_execution"],
  "operations": [
    {
      "id": "op-001",
      "operation": "initialize_model",
      "phase": "setup",
      "parameters": {},
      "depends_on": [],
      "creates": [],
      "description": "Create a new blank ETABS model.",
      "rollback_hint": null
    },
    {
      "id": "op-002",
      "operation": "set_units",
      "phase": "setup",
      "parameters": {
        "units": "kN-m"
      },
      "depends_on": ["op-001"],
      "creates": [],
      "description": null,
      "rollback_hint": null
    }
  ]
}
```

## Design Rule

The ETABS worker should reject any operation whose `operation` value is not in the allowlist. This keeps AI output declarative, auditable, and safer to execute.
