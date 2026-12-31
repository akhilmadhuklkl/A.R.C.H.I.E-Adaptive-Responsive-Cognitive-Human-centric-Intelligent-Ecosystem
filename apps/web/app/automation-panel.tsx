"use client";

type WorkflowExample = {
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

const workflowExamples: WorkflowExample[] = [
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

export default function AutomationPanel() {
  return (
    <section aria-labelledby="automation-title" className="automation-page">
      <div className="automation-page-heading">
        <div>
          <div className="eyebrow">
            <span className="eyebrow-line" />
            AUTOMATION INVENTORY
          </div>
          <h1 id="automation-title">
            Every workflow, <em>in view.</em>
          </h1>
          <p>See what a workflow would watch, check, and prepare before anything can happen.</p>
        </div>
      </div>

      <section aria-labelledby="automation-preview-title" className="automation-preview-banner">
        <div aria-hidden="true" className="automation-preview-symbol">
          ◷
        </div>
        <div className="automation-preview-copy">
          <span className="automation-preview-label">SYNTHETIC PREVIEW</span>
          <h2 id="automation-preview-title">No workflows are stored or running</h2>
          <p>
            The examples below are sample designs. They are not your automations and will not
            execute, access accounts, or create notifications.
          </p>
        </div>
      </section>

      <div aria-label="Automation inventory summary" className="automation-summary">
        <div className="automation-summary-card">
          <span>Enabled workflows</span>
          <strong>0</strong>
        </div>
        <div className="automation-summary-card">
          <span>Execution history</span>
          <strong>Not available</strong>
        </div>
        <div className="automation-summary-card">
          <span>Sample designs</span>
          <strong>{workflowExamples.length}</strong>
        </div>
      </div>

      <div className="automation-inventory-heading">
        <div>
          <span className="panel-kicker">EXAMPLE WORKFLOWS</span>
          <h2>What an inventory could show</h2>
        </div>
        <span className="automation-inventory-count">3 SAMPLE DESIGNS</span>
      </div>

      <ul aria-label="Synthetic workflow examples" className="automation-inventory-list">
        {workflowExamples.map((workflow) => (
          <li key={workflow.name}>
            <article
              aria-labelledby={`workflow-${workflow.id}`}
              className="automation-workflow-card"
            >
              <div className="automation-workflow-header">
                <div className="automation-workflow-mark" aria-hidden="true">
                  {workflow.statusTone === "deferred" ? "↗" : "◇"}
                </div>
                <span
                  className={`automation-workflow-status automation-status-${workflow.statusTone}`}
                >
                  {workflow.status}
                </span>
              </div>
              <h3 id={`workflow-${workflow.id}`}>{workflow.name}</h3>
              <p className="automation-workflow-summary">{workflow.summary}</p>
              <dl className="automation-workflow-details">
                <div>
                  <dt>Trigger</dt>
                  <dd>{workflow.trigger}</dd>
                </div>
                <div>
                  <dt>Condition</dt>
                  <dd>{workflow.condition}</dd>
                </div>
                <div>
                  <dt>Prepared action</dt>
                  <dd>{workflow.action}</dd>
                </div>
              </dl>
              <div className="automation-workflow-category">
                <span>Category</span>
                <strong>{workflow.category}</strong>
              </div>
            </article>
          </li>
        ))}
      </ul>

      <p className="automation-boundary-note">
        This preview is read-only. Workflow storage, approval controls, pause/resume, and execution
        history need separate implementation and release checks before they are available.
      </p>
    </section>
  );
}
