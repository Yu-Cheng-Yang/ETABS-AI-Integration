from uuid import uuid4

from pydantic import ValidationError

from app.schemas.structural_model import (
    DraftStructuralModel,
    StructuralModel,
    ValidatedStructuralModel,
    ValidationIssue,
)


def run_validation_agent(model: dict) -> dict:
    draft = None
    model_payload = model
    if "model" in model:
        try:
            draft = DraftStructuralModel.model_validate(model)
            model_payload = draft.model.model_dump()
        except ValidationError as exc:
            issues = [
                ValidationIssue(
                    code="draft_schema_error",
                    severity="error",
                    message=str(error["msg"]),
                    field_path=".".join(str(part) for part in error["loc"]),
                    blocking=True,
                )
                for error in exc.errors()
            ]
            return {
                "validated_model_id": str(uuid4()),
                "project_id": model.get("project_id", "unassigned"),
                "model_version_id": "invalid",
                "source_draft_id": model.get("draft_id"),
                "status": "invalid",
                "valid": False,
                "issues": [issue.model_dump() for issue in issues],
                "errors": [issue.model_dump() for issue in issues],
                "warnings": [],
                "model": model,
                "assumptions_approved": [],
                "assumptions_requiring_approval": [],
                "validation_summary": "Draft model failed schema validation.",
                "checked_rules": ["draft_schema"],
            }

    try:
        validated = StructuralModel.model_validate(model_payload)
    except ValidationError as exc:
        issues = [
            ValidationIssue(
                code="structural_model_schema_error",
                severity="error",
                message=str(error["msg"]),
                field_path=".".join(str(part) for part in error["loc"]),
                blocking=True,
            )
            for error in exc.errors()
        ]
        return {
            "validated_model_id": str(uuid4()),
            "project_id": model.get("project_id", "unassigned"),
            "model_version_id": "invalid",
            "source_draft_id": model.get("draft_id"),
            "status": "invalid",
            "valid": False,
            "issues": [issue.model_dump() for issue in issues],
            "errors": [issue.model_dump() for issue in issues],
            "warnings": [],
            "model": model_payload,
            "assumptions_approved": [],
            "assumptions_requiring_approval": [],
            "validation_summary": "Structural model failed schema validation.",
            "checked_rules": ["structural_model_schema"],
        }

    warnings: list[ValidationIssue] = []
    if draft:
        warnings.extend(
            ValidationIssue(
                code="draft_ambiguity",
                severity="warning",
                message=ambiguity,
                blocking=False,
            )
            for ambiguity in draft.ambiguities
        )
    if len(validated.stories) == 0:
        warnings.append(
            ValidationIssue(
                code="missing_stories",
                severity="error",
                message="Model has no stories.",
                field_path="stories",
                blocking=True,
            )
        )
    if not validated.frame_sections:
        warnings.append(
            ValidationIssue(
                code="missing_frame_sections",
                severity="warning",
                message="Model has no frame sections.",
                field_path="frame_sections",
                blocking=False,
            )
        )

    errors = [issue for issue in warnings if issue.severity == "error" or issue.blocking]
    status = "invalid" if errors else "valid_with_warnings" if warnings else "valid"
    assumptions = list(dict.fromkeys((draft.assumptions if draft else []) + validated.assumptions))
    if assumptions and status == "valid":
        status = "requires_engineer_approval"

    validated_model = ValidatedStructuralModel(
        validated_model_id=str(uuid4()),
        project_id=draft.project_id if draft else model.get("project_id", "unassigned"),
        model_version_id=str(uuid4()),
        source_draft_id=draft.draft_id if draft else model.get("draft_id"),
        model=validated,
        status=status,
        valid=not errors,
        issues=warnings,
        errors=errors,
        warnings=[issue for issue in warnings if issue not in errors],
        assumptions_approved=[],
        assumptions_requiring_approval=assumptions,
        validation_summary=(
            "Model is schema-valid, but warnings or approvals require engineer review."
            if warnings or assumptions
            else "Model is schema-valid and ready for ETABS planning."
        ),
        checked_rules=[
            "draft_schema",
            "structural_model_schema",
            "story_presence",
            "frame_section_presence",
            "assumption_review",
        ],
    )

    output = validated_model.model_dump()
    output["model"] = validated.model_dump()
    return output
