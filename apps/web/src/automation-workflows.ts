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
};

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
