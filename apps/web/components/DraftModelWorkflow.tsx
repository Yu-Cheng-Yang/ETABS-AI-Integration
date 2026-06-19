"use client";

import { useMemo, useState } from "react";

import { runDraftModelWorkflow, type DraftModelWorkflowResult } from "@/lib/api";

const sampleDescription =
  "Create a 3-story concrete office building, 30 m by 20 m, 5 m grid, 3.5 m story height.";

function JsonPreview({ value }: { value: unknown }) {
  return <pre className="json-preview">{JSON.stringify(value, null, 2)}</pre>;
}

export function DraftModelWorkflow() {
  const [description, setDescription] = useState(sampleDescription);
  const [result, setResult] = useState<DraftModelWorkflowResult | null>(null);
  const [activeTab, setActiveTab] = useState("brief");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const validationIssues = useMemo(
    () => result?.validated_model.issues ?? [],
    [result],
  );

  async function handleGenerate() {
    setIsLoading(true);
    setError(null);
    try {
      const workflow = await runDraftModelWorkflow(description);
      setResult(workflow);
      setActiveTab("brief");
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Workflow failed");
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <div className="workflow">
      <aside className="panel">
        <div>
          <p className="eyebrow">ETABS AI</p>
          <h1>Prompt to structural model</h1>
          <p className="summary">
            Run the first agent chain and review the generated ETABS model plan
            before automation.
          </p>
        </div>

        <label className="field">
          <span>Project description</span>
          <textarea
            value={description}
            onChange={(event) => setDescription(event.target.value)}
            rows={8}
          />
        </label>

        <button type="button" onClick={handleGenerate} disabled={isLoading}>
          {isLoading ? "Generating..." : "Generate draft model"}
        </button>

        {error ? <p className="error-text">{error}</p> : null}

        {result ? (
          <div className="summary-list">
            <div>
              <span>Status</span>
              <strong>{result.status}</strong>
            </div>
            <div>
              <span>Validation</span>
              <strong>{result.validated_model.status}</strong>
            </div>
            <div>
              <span>ETABS operations</span>
              <strong>{result.etabs_model_plan.operations.length}</strong>
            </div>
          </div>
        ) : null}
      </aside>

      <section className="results">
        {result ? (
          <>
            <div className="tabs" aria-label="Workflow results">
              {[
                ["brief", "Brief"],
                ["validation", "Validation"],
                ["plan", "ETABS Plan"],
                ["handoffs", "Handoffs"],
              ].map(([id, label]) => (
                <button
                  key={id}
                  type="button"
                  className={activeTab === id ? "tab active" : "tab"}
                  onClick={() => setActiveTab(id)}
                >
                  {label}
                </button>
              ))}
            </div>

            {activeTab === "brief" ? (
              <div className="result-grid">
                <section className="result-panel">
                  <h2>Project Brief</h2>
                  <JsonPreview value={result.brief} />
                </section>
                <section className="result-panel">
                  <h2>Draft Model</h2>
                  <JsonPreview value={result.draft_model.model} />
                </section>
              </div>
            ) : null}

            {activeTab === "validation" ? (
              <section className="result-panel">
                <h2>Validation Issues</h2>
                {validationIssues.length ? (
                  <ul className="issue-list">
                    {validationIssues.map((issue) => (
                      <li key={`${issue.code}-${issue.message}`}>
                        <strong>{issue.severity}</strong>
                        <span>{issue.message}</span>
                      </li>
                    ))}
                  </ul>
                ) : (
                  <p className="empty-state">No validation issues returned.</p>
                )}
                <JsonPreview value={result.validated_model} />
              </section>
            ) : null}

            {activeTab === "plan" ? (
              <section className="result-panel">
                <h2>ETABS Model Plan</h2>
                <div className="operation-list">
                  {result.etabs_model_plan.operations.map((operation) => (
                    <div key={operation.id}>
                      <span>{operation.id}</span>
                      <strong>{operation.operation}</strong>
                      <small>{operation.phase}</small>
                    </div>
                  ))}
                </div>
                <JsonPreview value={result.etabs_model_plan} />
              </section>
            ) : null}

            {activeTab === "handoffs" ? (
              <section className="result-panel">
                <h2>Agent Handoffs</h2>
                <JsonPreview value={result.handoffs} />
              </section>
            ) : null}
          </>
        ) : (
          <div className="empty-workflow">
            <h2>Ready for the first vertical slice</h2>
            <p>
              Generate a draft model to see the agent handoffs, validation
              result, and ETABS operation plan.
            </p>
          </div>
        )}
      </section>
    </div>
  );
}
