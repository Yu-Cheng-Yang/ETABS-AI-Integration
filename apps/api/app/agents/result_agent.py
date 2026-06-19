from app.schemas.agent_contracts import ResultSummary


def run_result_agent(analysis_results: dict) -> dict:
    summary = ResultSummary(
        project_id=analysis_results.get("project_id", "unassigned"),
        analysis_run_id=analysis_results.get("analysis_run_id", "unassigned"),
        summary="Result interpretation placeholder.",
        key_issues=[],
        limitations=["This is a placeholder summary until ETABS result extraction is implemented."],
        recommended_next_actions=[],
        chart_data={},
    )
    return summary.model_dump()
