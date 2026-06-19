from uuid import uuid4

from app.schemas.structural_model import EtabsModelPlan, EtabsOperation


def run_model_planning_agent(model: dict) -> dict:
    if "model" in model and "validated_model_id" in model:
        validated_wrapper = model
        model = validated_wrapper["model"]
        model["project_id"] = validated_wrapper["project_id"]
        model["model_version_id"] = validated_wrapper["model_version_id"]

    operations = [
        EtabsOperation(
            id="op-001",
            operation="initialize_model",
            phase="setup",
            parameters={},
            description="Create a new blank ETABS model.",
        ),
        EtabsOperation(
            id="op-002",
            operation="set_units",
            phase="setup",
            parameters={"units": model["units"]},
            depends_on=["op-001"],
        ),
        EtabsOperation(
            id="op-003",
            operation="define_stories",
            phase="definitions",
            parameters={"stories": model["stories"]},
            depends_on=["op-002"],
            creates=[story["name"] for story in model["stories"]],
        ),
        EtabsOperation(
            id="op-004",
            operation="define_grid",
            phase="definitions",
            parameters={"grid": model["grid"]},
            depends_on=["op-002"],
        ),
        EtabsOperation(
            id="op-005",
            operation="define_material",
            phase="definitions",
            parameters={"materials": model["materials"]},
            depends_on=["op-002"],
            creates=[material["name"] for material in model["materials"]],
        ),
        EtabsOperation(
            id="op-006",
            operation="define_frame_section",
            phase="definitions",
            parameters={"frame_sections": model["frame_sections"]},
            depends_on=["op-005"],
            creates=[section["name"] for section in model["frame_sections"]],
        ),
        EtabsOperation(
            id="op-007",
            operation="save_model",
            phase="persistence",
            parameters={"filename": "draft_model.edb"},
            depends_on=["op-003", "op-004", "op-006"],
        ),
    ]
    return EtabsModelPlan(
        plan_id=str(uuid4()),
        project_id=model.get("project_id", "unassigned"),
        model_version_id=model.get("model_version_id", "draft"),
        units=model["units"],
        target_etabs_version=None,
        assumptions=model.get("assumptions", []),
        warnings=[],
        operations=operations,
        required_approvals=["engineer_review_before_etabs_execution"],
    ).model_dump()
