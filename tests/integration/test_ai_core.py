from uuid import uuid4

from app.agents.intake_agent import run_intake_agent
from app.agents.parsing_agent import run_parsing_agent
from app.ai.services.evaluation import score_expected_fields


def test_ai_core_mock_intake_and_parsing_extract_basic_building_intent():
    description = (
        "Create a 3-story concrete office building, 30 m by 20 m, "
        "5 m grid, 3.5 m story height."
    )

    brief = run_intake_agent(project_id=uuid4(), description=description)
    draft = run_parsing_agent(brief)
    model = draft["model"]

    score = score_expected_fields(
        actual={
            "units": brief["units"],
            "structural_system": brief["structural_system"],
            "story_count": len(model["stories"]),
            "x_bay_count": len(model["grid"]["x_spacing_m"]),
            "y_bay_count": len(model["grid"]["y_spacing_m"]),
        },
        expected={
            "units": "kN-m",
            "structural_system": "concrete moment frame",
            "story_count": 3,
            "x_bay_count": 6,
            "y_bay_count": 4,
        },
    )

    assert score["score"] == 1.0
    assert brief["ai_trace"]["provider"] == "mock"
    assert draft["ai_trace"]["provider"] == "mock"
