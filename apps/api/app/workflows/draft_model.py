from uuid import UUID

from app.agents.handoff import create_handoff
from app.agents.intake_agent import run_intake_agent
from app.agents.model_planning_agent import run_model_planning_agent
from app.agents.parsing_agent import run_parsing_agent
from app.agents.validation_agent import run_validation_agent
from app.schemas.workflow import AgentRunLog, DraftModelWorkflowResult


def run_draft_model_workflow(project_id: UUID, description: str) -> dict:
    brief = run_intake_agent(project_id=project_id, description=description)
    draft_model = run_parsing_agent(brief=brief)
    validated_model = run_validation_agent(model=draft_model)
    etabs_model_plan = run_model_planning_agent(model=validated_model)

    handoffs = [
        create_handoff(
            from_agent="intake_agent",
            to_agent="parsing_agent",
            payload_type="ProjectBrief",
            payload=brief,
            status="ready",
        ),
        create_handoff(
            from_agent="parsing_agent",
            to_agent="validation_agent",
            payload_type="DraftStructuralModel",
            payload=draft_model,
            status="ready",
            warnings=draft_model.get("ambiguities", []),
        ),
        create_handoff(
            from_agent="validation_agent",
            to_agent="model_planning_agent",
            payload_type="ValidatedStructuralModel",
            payload=validated_model,
            status=(
                "requires_approval"
                if validated_model.get("assumptions_requiring_approval")
                else "ready"
            ),
            warnings=[
                issue["message"] for issue in validated_model.get("warnings", [])
            ],
            approval_required=bool(
                validated_model.get("assumptions_requiring_approval")
            ),
            approval_reason=(
                "Engineer review is required before ETABS execution."
                if validated_model.get("assumptions_requiring_approval")
                else None
            ),
            blocking_issues=[
                issue["message"] for issue in validated_model.get("errors", [])
            ],
        ),
        create_handoff(
            from_agent="model_planning_agent",
            to_agent="etabs_automation_agent",
            payload_type="EtabsModelPlan",
            payload=etabs_model_plan,
            status="requires_approval",
            approval_required=True,
            approval_reason="Engineer review is required before creating or overwriting an ETABS model.",
        ),
    ]

    agent_runs = [
        AgentRunLog(
            agent_name="intake_agent",
            input_payload={"project_id": str(project_id), "description": description},
            output_payload=brief,
        ),
        AgentRunLog(
            agent_name="parsing_agent",
            input_payload=brief,
            output_payload=draft_model,
        ),
        AgentRunLog(
            agent_name="validation_agent",
            input_payload=draft_model,
            output_payload=validated_model,
        ),
        AgentRunLog(
            agent_name="model_planning_agent",
            input_payload=validated_model,
            output_payload=etabs_model_plan,
        ),
    ]

    result = DraftModelWorkflowResult(
        project_id=str(project_id),
        status="complete",
        brief=brief,
        draft_model=draft_model,
        validated_model=validated_model,
        etabs_model_plan=etabs_model_plan,
        handoffs=handoffs,
        agent_runs=agent_runs,
    )
    return result.model_dump()
