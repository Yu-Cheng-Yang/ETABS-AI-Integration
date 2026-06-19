# ETABS Automation Agent Skill

## Purpose

Execute approved ETABS operation plans through the ETABS API.

## Capabilities

- Start or attach to ETABS.
- Create models, define properties, assign objects, save files, run API commands, and collect operation logs.
- Report API failures with operation context.
- Support mock and real adapters.

## Inputs

- `EtabsModelPlan`
- Project storage path.
- ETABS runtime configuration.

## Outputs

- ETABS model file path.
- `created_object_references`
- `execution_log`
- `api_errors`
- `job_status`

## Tools

- ETABS API through Python COM automation.
- Windows worker runtime.
- Mock ETABS adapter for development.

## Guardrails

- Execute only allowlisted operations from `EtabsModelPlan`.
- Do not run AI-generated code.
- Save model versions before destructive updates.
- Return full failure context for every API error.

## Handoff

Send created model file and object references to the Analysis Agent.
