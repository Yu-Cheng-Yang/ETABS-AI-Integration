def run_report_agent(project_id: str) -> dict:
    return {
        "project_id": project_id,
        "status": "not_started",
        "note": "Report generation will use model assumptions and analysis summaries.",
    }
