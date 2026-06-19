from uuid import uuid4

from app.workflows.draft_model import run_draft_model_workflow


def test_draft_model_workflow_returns_agent_chain_contracts():
    result = run_draft_model_workflow(
        project_id=uuid4(),
        description=(
            "Create a 3-story concrete office building, 30 m by 20 m, "
            "5 m grid, 3.5 m story height."
        ),
    )

    assert result["status"] == "complete"
    assert result["brief"]["units"] == "kN-m"
    assert result["draft_model"]["model"]["structural_system"] == "concrete moment frame"
    assert result["validated_model"]["valid"] is True
    assert result["etabs_model_plan"]["operations"][0]["operation"] == "initialize_model"
    assert len(result["handoffs"]) == 4
    assert len(result["agent_runs"]) == 4
