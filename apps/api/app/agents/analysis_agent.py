from app.schemas.agent_contracts import AnalysisRun


def run_analysis_agent(model_id: str) -> dict:
    run = AnalysisRun(
        project_id="unassigned",
        model_version_id=model_id,
        status="not_started",
        warnings=["Real analysis execution belongs in the ETABS worker."],
    )
    return run.model_dump()
