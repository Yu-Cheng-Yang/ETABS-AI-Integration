from app.schemas.agent_contracts import AgentHandoff, AgentName, HandoffStatus


def create_handoff(
    *,
    from_agent: AgentName,
    to_agent: AgentName,
    payload_type: str,
    payload: dict,
    status: HandoffStatus = "ready",
    warnings: list[str] | None = None,
    approval_required: bool = False,
    approval_reason: str | None = None,
    blocking_issues: list[str] | None = None,
) -> dict:
    handoff = AgentHandoff(
        from_agent=from_agent,
        to_agent=to_agent,
        payload_type=payload_type,
        payload=payload,
        status=status,
        warnings=warnings or [],
        approval_required=approval_required,
        approval_reason=approval_reason,
        blocking_issues=blocking_issues or [],
    )
    return handoff.model_dump()
