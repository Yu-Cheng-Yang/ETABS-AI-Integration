from typing import Any, Literal
from uuid import uuid4

from pydantic import BaseModel, Field


AgentName = Literal[
    "intake_agent",
    "parsing_agent",
    "retrieval_agent",
    "validation_agent",
    "model_planning_agent",
    "etabs_automation_agent",
    "analysis_agent",
    "result_interpretation_agent",
    "visualization_agent",
    "report_agent",
    "frontend",
]

HandoffStatus = Literal[
    "ready",
    "blocked",
    "requires_approval",
    "failed",
]


class ProjectBrief(BaseModel):
    brief_id: str = Field(default_factory=lambda: str(uuid4()))
    project_id: str
    description: str
    units: str = "kN-m"
    location: str | None = None
    design_code: str | None = None
    building_type: str | None = None
    plan_dimensions: dict[str, Any] = Field(default_factory=dict)
    story_count: int | None = None
    typical_story_height: float | None = None
    grid_spacing: dict[str, Any] = Field(default_factory=dict)
    material_system: str | None = None
    structural_system: str | None = None
    lateral_system: str | None = None
    load_information: dict[str, Any] = Field(default_factory=dict)
    analysis_intent: list[str] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)
    assumptions: list[str] = Field(default_factory=list)
    clarification_questions: list[str] = Field(default_factory=list)


class AgentHandoff(BaseModel):
    handoff_id: str = Field(default_factory=lambda: str(uuid4()))
    from_agent: AgentName
    to_agent: AgentName
    payload_type: str
    payload: dict[str, Any]
    status: HandoffStatus = "ready"
    warnings: list[str] = Field(default_factory=list)
    approval_required: bool = False
    approval_reason: str | None = None
    blocking_issues: list[str] = Field(default_factory=list)


class AnalysisResultTable(BaseModel):
    name: str
    columns: list[str]
    rows: list[dict[str, Any]] = Field(default_factory=list)


class AnalysisRun(BaseModel):
    analysis_run_id: str = Field(default_factory=lambda: str(uuid4()))
    project_id: str
    model_version_id: str
    etabs_model_file: str | None = None
    status: Literal["queued", "running", "complete", "failed", "not_started"]
    warnings: list[str] = Field(default_factory=list)
    errors: list[str] = Field(default_factory=list)
    result_tables: list[AnalysisResultTable] = Field(default_factory=list)
    artifacts: list[str] = Field(default_factory=list)


class ResultSummary(BaseModel):
    result_summary_id: str = Field(default_factory=lambda: str(uuid4()))
    project_id: str
    analysis_run_id: str
    summary: str
    key_issues: list[str] = Field(default_factory=list)
    limitations: list[str] = Field(default_factory=list)
    recommended_next_actions: list[str] = Field(default_factory=list)
    chart_data: dict[str, Any] = Field(default_factory=dict)


class ViewerNode(BaseModel):
    id: str
    x: float
    y: float
    z: float


class ViewerMember(BaseModel):
    id: str
    start_node_id: str
    end_node_id: str
    section: str | None = None
    element_type: str = "frame"


class ViewerScene(BaseModel):
    viewer_scene_id: str = Field(default_factory=lambda: str(uuid4()))
    project_id: str
    model_version_id: str
    units: str = "kN-m"
    nodes: list[ViewerNode] = Field(default_factory=list)
    members: list[ViewerMember] = Field(default_factory=list)
    stories: list[dict[str, Any]] = Field(default_factory=list)
    result_color_maps: dict[str, Any] = Field(default_factory=dict)
    element_metadata: dict[str, Any] = Field(default_factory=dict)
