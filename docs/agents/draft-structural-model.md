# DraftStructuralModel

`DraftStructuralModel` is the Parsing Agent output. It wraps the first structured model extracted from the user's description and records the uncertainty around that extraction.

It is intentionally different from `StructuralModel`:

- `DraftStructuralModel` is an AI-generated draft with confidence, ambiguities, and missing information.
- `StructuralModel` is the core model payload.
- `ValidatedStructuralModel` is produced later by the Validation Agent after schema and engineering checks.

## Fields

- `draft_id`: Unique ID for this draft.
- `project_id`: Project that owns the draft.
- `brief_id`: Optional project brief ID used to create the draft.
- `model`: Structured model payload matching `StructuralModel`.
- `confidence_by_category`: Confidence scores from 0 to 1 for categories such as geometry, materials, sections, and loads.
- `ambiguities`: Items the parser could not resolve confidently.
- `assumptions`: Inferred values requiring engineer review.
- `missing_information`: Information needed before reliable analysis.
- `source_prompt`: Original user description.
- `retrieval_references`: Sources used by the parser, such as office templates or ETABS notes.

## Validation Rule

The Validation Agent must treat `ambiguities`, low confidence categories, and missing information as warnings or blocking issues before an `EtabsModelPlan` is created.
