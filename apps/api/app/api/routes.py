from uuid import UUID, uuid4

from fastapi import APIRouter

from app.ai.diagnostics import get_ai_provider_diagnostics
from app.agents.intake_agent import run_intake_agent
from app.agents.model_planning_agent import run_model_planning_agent
from app.agents.parsing_agent import run_parsing_agent
from app.agents.retrieval_agent import run_retrieval_agent
from app.agents.skill_registry import AGENT_SKILLS
from app.agents.validation_agent import run_validation_agent
from app.schemas.project import ProjectCreate, ProjectRead
from app.schemas.workflow import DraftModelWorkflowRequest
from app.workflows.draft_model import run_draft_model_workflow

router = APIRouter(prefix="/api")


@router.post("/projects", response_model=ProjectRead)
def create_project(payload: ProjectCreate) -> ProjectRead:
    return ProjectRead(id=uuid4(), name=payload.name, description=payload.description)


@router.get("/agents/skills")
def agent_skills() -> dict:
    return {"skills": AGENT_SKILLS}


@router.get("/ai/provider")
def ai_provider() -> dict:
    return get_ai_provider_diagnostics()


@router.get("/agents/retrieve")
def retrieve(query: str, agent: str = "intake_agent") -> dict:
    return run_retrieval_agent(query=query, agent=agent)


@router.post("/projects/{project_id}/agents/intake")
def intake(project_id: UUID, description: str) -> dict:
    return run_intake_agent(project_id=project_id, description=description)


@router.post("/projects/{project_id}/agents/parse")
def parse(project_id: UUID, description: str) -> dict:
    brief = run_intake_agent(project_id=project_id, description=description)
    return run_parsing_agent(brief=brief)


@router.post("/projects/{project_id}/agents/validate")
def validate(project_id: UUID, description: str) -> dict:
    brief = run_intake_agent(project_id=project_id, description=description)
    model = run_parsing_agent(brief=brief)
    return run_validation_agent(model=model)


@router.post("/projects/{project_id}/agents/model-plan")
def model_plan(project_id: UUID, description: str) -> dict:
    brief = run_intake_agent(project_id=project_id, description=description)
    model = run_parsing_agent(brief=brief)
    validated = run_validation_agent(model=model)
    return run_model_planning_agent(model=validated)


@router.post("/projects/{project_id}/workflows/draft-model")
def draft_model_workflow(
    project_id: UUID, payload: DraftModelWorkflowRequest
) -> dict:
    return run_draft_model_workflow(
        project_id=project_id,
        description=payload.description,
    )
