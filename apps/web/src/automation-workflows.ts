export type WorkflowExample = {
  id: string;
  name: string;
  summary: string;
  trigger: string;
  condition: string;
  action: string;
  category: string;
  status: string;
  statusTone: "preview" | "deferred";
  dryRun?: {
    trigger: string;
    condition: string;
    proposedAction: string;
  };
};

export const consequentialActionApprovalExample = {
  action: "Send one sample message",
  destination: "Example Contact (synthetic)",
  content: "This is a synthetic approval example.",
} as const;

export const executionLimitPolicyExample = {
  maxRunDurationSeconds: 60,
  maxConcurrentRunsPerWorkflow: 1,
  maxAttemptsForReadOnlyActions: 3,
  retryDelaysSeconds: [1, 5],
  maxAutomaticAttemptsForConsequentialActions: 1,
  missedRunPolicy: "Mark missed; never catch up automatically",
  ambiguousOutcomePolicy: "Stop and require owner review before any retry",
} as const;

export const duplicateDeliveryExample = {
  workflowLabel: "Synthetic sample workflow",
  idempotencyKey: "synthetic:workflow-001:occurrence-001:action-001",
} as const;

export function classifyDuplicateDeliveryKeys(keys: readonly string[]) {
  const seenKeys = new Set<string>();
  return keys.map((key) => {
    if (seenKeys.has(key)) return "suppressed" as const;
    seenKeys.add(key);
    return "accepted" as const;
  });
}

export const workflowExamples: WorkflowExample[] = [
  {
    id: "morning-plan",
    name: "Morning plan preview",
    summary: "A sample schedule that prepares a plan for your review.",
    trigger: "Weekdays · 8:30 AM local time",
    condition: "Only when sample tasks are still open",
    action: "Prepare a daily plan preview",
    category: "Prepare for review",
    status: "Sample · not enabled",
    statusTone: "preview",
    dryRun: {
      trigger: "Synthetic schedule event",
      condition: "Assumed match: sample tasks remain open",
      proposedAction: "A daily plan preview would be prepared",
    },
  },
  {
    id: "task-follow-up",
    name: "Task follow-up preview",
    summary: "A sample app event that could call attention to an overdue task.",
    trigger: "Synthetic task status change",
    condition: "Task is overdue and remains incomplete",
    action: "Show a review prompt",
    category: "Informational",
    status: "Sample · not enabled",
    statusTone: "preview",
    dryRun: {
      trigger: "Synthetic task status event",
      condition: "Assumed match: sample task is overdue and incomplete",
      proposedAction: "A review prompt would be shown",
    },
  },
  {
    id: "calendar-review",
    name: "Calendar change review",
    summary: "A future provider example. No calendar is connected.",
    trigger: "External calendar event · deferred",
    condition: "Approved provider and permission would be required",
    action: "Read-only review preview",
    category: "External read-only",
    status: "Deferred · no provider",
    statusTone: "deferred",
  },
];
