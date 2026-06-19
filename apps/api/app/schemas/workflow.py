from typing import Any, Literal
from uuid import uuid4

from pydantic import BaseModel, Field


class DraftModelWorkflowRequest(BaseModel):
    description: str = Field(min_length=1)


class AgentRunLog(BaseModel):
    agent_run_id: str = Field(default_factory=lambda: str(uuid4()))
    agent_name: str
    status: Literal["complete", "failed", "blocked"] = "complete"
    input_payload: dict[str, Any] = Field(default_factory=dict)
    output_payload: dict[str, Any] = Field(default_factory=dict)


class DraftModelWorkflowResult(BaseModel):
    workflow_id: str = Field(default_factory=lambda: str(uuid4()))
    project_id: str
    status: Literal["complete", "failed", "blocked"] = "complete"
    brief: dict[str, Any]
    draft_model: dict[str, Any]
    validated_model: dict[str, Any]
    etabs_model_plan: dict[str, Any]
    handoffs: list[dict[str, Any]] = Field(default_factory=list)
    agent_runs: list[AgentRunLog] = Field(default_factory=list)
