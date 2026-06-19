# Agents

Each agent has a narrow responsibility and must produce typed outputs that can be validated before being used by the next step.

See `Etabs_ai_project.md` for the full agent list and workflow.

The executable skill contracts are documented in `packages/skills`:

- `intake-agent.md`
- `parsing-agent.md`
- `retrieval-agent.md`
- `validation-agent.md`
- `model-planning-agent.md`
- `etabs-automation-agent.md`
- `analysis-agent.md`
- `result-interpretation-agent.md`
- `visualization-agent.md`
- `report-agent.md`

Use `packages/skills/agent-skills.json` as the machine-readable index when wiring orchestration, test cases, or UI status displays.

The formal handoff map is defined in `agent-handoffs.md`.
The Intake Agent knowledge-store design is defined in `intake-knowledge-store.md`.
The Parsing Agent output contract is defined in `draft-structural-model.md`.
The Validation Agent output contract is defined in `validated-structural-model.md`.
