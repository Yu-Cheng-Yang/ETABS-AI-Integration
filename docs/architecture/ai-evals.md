# AI Evals

The AI eval suite measures whether the AI core understands structural user input correctly.

It runs the agent chain:

```text
description -> Intake Agent -> Parsing Agent
```

Then it scores extracted fields such as:

- units
- structural system
- building type
- material system
- lateral system
- location
- design code
- story count
- story height
- grid bay count
- load patterns
- load cases and combinations
- slab system
- support count
- expected missing information

## Run Evals

From `apps/api`:

```powershell
python -m app.ai.evals.runner
```

For full JSON output:

```powershell
python -m app.ai.evals.runner --json
```

Save a report to `tmp/evals`:

```powershell
python -m app.ai.evals.runner --save
```

For real providers with tighter rate limits, run fewer cases:

```powershell
python -m app.ai.evals.runner --limit 1
```

Or run one named case:

```powershell
python -m app.ai.evals.runner --case simple_concrete_office
```

Run one named case and save the report:

```powershell
python -m app.ai.evals.runner --case simple_concrete_office --save
```

By default, provider errors are captured per case so one failed request does not discard the whole report. Use `--fail-fast` when debugging.

## Compare Reports

Compare two saved reports:

```powershell
python -m app.ai.evals.compare ..\..\tmp\evals\mock-latest.json ..\..\tmp\evals\gemini-latest.json
```

For JSON comparison output:

```powershell
python -m app.ai.evals.compare ..\..\tmp\evals\mock-latest.json ..\..\tmp\evals\gemini-latest.json --json
```

Reports include metadata:

- provider
- configured provider
- model
- timestamp
- case count
- error count

## Cases

Eval cases live in:

```text
apps/api/app/ai/evals/cases/
```

Each case includes:

- `name`
- `description`
- expected brief fields
- expected model fields
- expected missing-information phrases

## Why This Matters

AI prompt work needs a scoreboard. These evals let us improve prompts, schemas, and knowledge documents without guessing whether the AI layer is getting better.
