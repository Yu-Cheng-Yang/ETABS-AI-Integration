from app.ai.services.normalization import normalize_ai_payload_for_task
from app.schemas.agent_contracts import ProjectBrief


def test_intake_normalization_fills_metadata_and_parses_dimension_strings():
    payload = {
        "building_type": "Office",
        "plan_dimensions": "40 m x 25 m",
        "grid_spacing": "5 m",
        "units": "kN-m",
        "structural_system": "concrete moment frame",
    }

    normalized = normalize_ai_payload_for_task(
        payload,
        task="intake",
        metadata={
            "project_id": "project-1",
            "description": "Create a 5-story concrete office building.",
        },
    )
    brief = ProjectBrief.model_validate(normalized)

    assert brief.project_id == "project-1"
    assert brief.description == "Create a 5-story concrete office building."
    assert brief.plan_dimensions["length"] == 40.0
    assert brief.plan_dimensions["width"] == 25.0
    assert brief.grid_spacing["typical"] == 5.0
