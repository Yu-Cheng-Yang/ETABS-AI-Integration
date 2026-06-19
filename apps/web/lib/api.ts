const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export async function apiHealth(): Promise<{ status: string }> {
  const response = await fetch(`${API_BASE_URL}/health`);
  if (!response.ok) {
    throw new Error("API health check failed");
  }
  return response.json();
}

export type ValidationIssue = {
  code: string;
  severity: string;
  message: string;
  field_path?: string | null;
  blocking: boolean;
};

export type EtabsOperation = {
  id: string;
  operation: string;
  phase: string;
  parameters: Record<string, unknown>;
  depends_on: string[];
  creates: string[];
  description?: string | null;
  rollback_hint?: string | null;
};

export type DraftModelWorkflowResult = {
  workflow_id: string;
  project_id: string;
  status: string;
  brief: Record<string, unknown>;
  draft_model: {
    model: Record<string, unknown>;
    [key: string]: unknown;
  };
  validated_model: {
    status: string;
    valid: boolean;
    issues: ValidationIssue[];
    [key: string]: unknown;
  };
  etabs_model_plan: {
    operations: EtabsOperation[];
    [key: string]: unknown;
  };
  handoffs: unknown[];
  agent_runs: unknown[];
};

export async function runDraftModelWorkflow(
  description: string,
): Promise<DraftModelWorkflowResult> {
  const projectResponse = await fetch(`${API_BASE_URL}/api/projects`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      name: "Draft ETABS model",
      description,
    }),
  });

  if (!projectResponse.ok) {
    throw new Error("Project creation failed");
  }

  const project = (await projectResponse.json()) as { id: string };
  const workflowResponse = await fetch(
    `${API_BASE_URL}/api/projects/${project.id}/workflows/draft-model`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ description }),
    },
  );

  if (!workflowResponse.ok) {
    throw new Error("Draft model workflow failed");
  }

  return workflowResponse.json();
}
