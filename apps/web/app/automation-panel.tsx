"use client";

import { useState } from "react";
import { workflowExamples } from "../src/automation-workflows";

export default function AutomationPanel() {
  const [pausedPreviews, setPausedPreviews] = useState<Set<string>>(() => new Set());

  function togglePreviewPause(workflowId: string) {
    setPausedPreviews((current) => {
      const next = new Set(current);
      if (next.has(workflowId)) {
        next.delete(workflowId);
      } else {
        next.add(workflowId);
      }
      return next;
    });
  }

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

      <p className="automation-control-disclaimer">
        Pause and resume are simulated on this page only. The examples remain disabled, changes
        reset when you leave or reload, and no workflow can run.
      </p>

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
        {workflowExamples.map((workflow) => {
          const isPaused = pausedPreviews.has(workflow.id);

          return (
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
                {workflow.statusTone === "preview" && (
                  <div className="automation-workflow-controls">
                    <button
                      aria-pressed={isPaused}
                      aria-label={`Simulate ${isPaused ? "resume" : "pause"} ${workflow.name}`}
                      className="automation-workflow-control"
                      onClick={() => togglePreviewPause(workflow.id)}
                      type="button"
                    >
                      Simulate {isPaused ? "resume" : "pause"}
                    </button>
                    <span aria-live="polite">Preview state: {isPaused ? "paused" : "ready"}</span>
                  </div>
                )}
              </article>
            </li>
          );
        })}
      </ul>

      <p className="automation-boundary-note">
        Workflow storage, approval controls, actual pause/resume behavior, and execution history
        need separate implementation and release checks before they are available.
      </p>
    </section>
  );
}
