AGENT_SKILLS = {
    "intake_agent": {
        "skill_file": "packages/skills/intake-agent.md",
        "primary_output": "ProjectBrief",
        "next_agent": "parsing_agent",
    },
    "parsing_agent": {
        "skill_file": "packages/skills/parsing-agent.md",
        "primary_output": "DraftStructuralModel",
        "next_agent": "validation_agent",
    },
    "retrieval_agent": {
        "skill_file": "packages/skills/retrieval-agent.md",
        "primary_output": "retrieval_matches",
        "next_agent": "requesting_agent",
    },
    "validation_agent": {
        "skill_file": "packages/skills/validation-agent.md",
        "primary_output": "ValidatedStructuralModel",
        "next_agent": "model_planning_agent",
    },
    "model_planning_agent": {
        "skill_file": "packages/skills/model-planning-agent.md",
        "primary_output": "EtabsModelPlan",
        "next_agent": "etabs_automation_agent",
    },
    "etabs_automation_agent": {
        "skill_file": "packages/skills/etabs-automation-agent.md",
        "primary_output": "ETABS model file",
        "next_agent": "analysis_agent",
    },
    "analysis_agent": {
        "skill_file": "packages/skills/analysis-agent.md",
        "primary_output": "AnalysisRun",
        "next_agent": "result_interpretation_agent",
    },
    "result_interpretation_agent": {
        "skill_file": "packages/skills/result-interpretation-agent.md",
        "primary_output": "ResultSummary",
        "next_agent": "report_agent",
    },
    "visualization_agent": {
        "skill_file": "packages/skills/visualization-agent.md",
        "primary_output": "ViewerScene",
        "next_agent": "frontend",
    },
    "report_agent": {
        "skill_file": "packages/skills/report-agent.md",
        "primary_output": "Report artifact",
        "next_agent": "frontend",
    },
}
