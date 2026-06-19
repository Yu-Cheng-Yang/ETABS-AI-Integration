# Agent Skills

This directory defines the operating skill for each project agent. A skill is the agent's contract: what it can do, what input it expects, what output it must produce, which tools it may use, and which guardrails it must follow.

Use these files when implementing prompts, backend orchestration, tests, and audit logs.

## Skill Index

- [Intake Agent](intake-agent.md)
- [Parsing Agent](parsing-agent.md)
- [Retrieval Agent](retrieval-agent.md)
- [Validation Agent](validation-agent.md)
- [Model Planning Agent](model-planning-agent.md)
- [ETABS Automation Agent](etabs-automation-agent.md)
- [Analysis Agent](analysis-agent.md)
- [Result Interpretation Agent](result-interpretation-agent.md)
- [Visualization Agent](visualization-agent.md)
- [Report Agent](report-agent.md)

## Common Rules

- Every agent must produce structured output.
- Every output must include assumptions, warnings, and confidence where relevant.
- AI agents must not generate executable ETABS or Python code for direct execution.
- ETABS execution must happen only through allowlisted operations.
- Engineering assumptions must be visible to the user before analysis or reporting.
- Agent runs must be auditable and linked to project/version IDs.
