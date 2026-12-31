"use client";

import { useState } from "react";
import {
  classifyDuplicateDeliveryKeys,
  consequentialActionApprovalExample,
  duplicateDeliveryExample,
  executionLimitPolicyExample,
  failureNotificationExamples,
  scheduleEdgeCaseExamples,
  untrustedEventInstructionExample,
  workflowExamples,
} from "../src/automation-workflows";

export default function AutomationPanel() {
  const [pausedPreviews, setPausedPreviews] = useState<Set<string>>(() => new Set());
  const [openDryRunId, setOpenDryRunId] = useState<string | null>(null);
  const [approvalPreviewState, setApprovalPreviewState] = useState<
    "pending" | "approved" | "denied"
  >("pending");
  const [duplicatePreviewComplete, setDuplicatePreviewComplete] = useState(false);
  const [scheduleEdgeCaseId, setScheduleEdgeCaseId] = useState("missed");
  const [failureNotificationType, setFailureNotificationType] = useState<"failed" | "unknown">(
    "failed",
  );
  const scheduleEdgeCase =
    scheduleEdgeCaseExamples.find(({ id }) => id === scheduleEdgeCaseId) ??
    scheduleEdgeCaseExamples[0];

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

  function toggleDryRun(workflowId: string) {
    setOpenDryRunId((current) => (current === workflowId ? null : workflowId));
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
                {workflow.dryRun && (
                  <>
                    <button
                      aria-controls={`workflow-dry-run-${workflow.id}`}
                      aria-expanded={openDryRunId === workflow.id}
                      aria-label={`${openDryRunId === workflow.id ? "Close" : "Preview"} dry run for ${workflow.name}`}
                      className="automation-dry-run-trigger"
                      onClick={() => toggleDryRun(workflow.id)}
                      type="button"
                    >
                      {openDryRunId === workflow.id ? "Close dry-run preview" : "Preview dry run"}
                    </button>
                    <section
                      aria-label={`Dry-run preview for ${workflow.name}`}
                      className="automation-dry-run-panel"
                      hidden={openDryRunId !== workflow.id}
                      id={`workflow-dry-run-${workflow.id}`}
                    >
                      <span className="automation-dry-run-label">SYNTHETIC DRY RUN</span>
                      <p className="automation-dry-run-boundary">
                        No workflow was executed and no data was changed.
                      </p>
                      <dl className="automation-dry-run-details">
                        <div>
                          <dt>Simulated trigger</dt>
                          <dd>{workflow.dryRun.trigger}</dd>
                        </div>
                        <div>
                          <dt>Assumed condition</dt>
                          <dd>{workflow.dryRun.condition}</dd>
                        </div>
                        <div>
                          <dt>Prepared result</dt>
                          <dd>{workflow.dryRun.proposedAction}</dd>
                        </div>
                      </dl>
                    </section>
                  </>
                )}
              </article>
            </li>
          );
        })}
      </ul>

      <section aria-labelledby="automation-approval-title" className="automation-approval-preview">
        <div className="automation-approval-heading">
          <div>
            <span className="automation-dry-run-label">CONSEQUENTIAL ACTION · DISABLED</span>
            <h2 id="automation-approval-title">Approval gate preview</h2>
          </div>
          <span className="automation-approval-status">SYNTHETIC</span>
        </div>
        <p className="automation-approval-copy">
          This sample demonstrates an action-specific approval step. No provider is connected and no
          external action can be sent from this preview.
        </p>
        <dl className="automation-approval-details">
          <div>
            <dt>Action</dt>
            <dd>{consequentialActionApprovalExample.action}</dd>
          </div>
          <div>
            <dt>Destination</dt>
            <dd>{consequentialActionApprovalExample.destination}</dd>
          </div>
          <div>
            <dt>Exact sample content</dt>
            <dd>{consequentialActionApprovalExample.content}</dd>
          </div>
        </dl>
        <p className="automation-approval-boundary">
          A real approval would need to match the exact action, destination, and content shown.
          Approval duration and standing authorization remain undecided in P10-C02.
        </p>
        <div aria-live="polite" className="automation-approval-result" role="status">
          {approvalPreviewState === "pending" &&
            "Preview status: awaiting a simulated approval choice."}
          {approvalPreviewState === "approved" &&
            "Preview status: sample approval accepted. No action was sent."}
          {approvalPreviewState === "denied" &&
            "Preview status: sample approval denied. No action was sent."}
        </div>
        <div className="automation-approval-controls">
          {approvalPreviewState === "pending" ? (
            <>
              <button
                className="automation-approval-button"
                onClick={() => setApprovalPreviewState("approved")}
                type="button"
              >
                Simulate approval
              </button>
              <button
                className="automation-approval-button automation-approval-button-secondary"
                onClick={() => setApprovalPreviewState("denied")}
                type="button"
              >
                Simulate denial
              </button>
            </>
          ) : (
            <button
              className="automation-approval-button automation-approval-button-secondary"
              onClick={() => setApprovalPreviewState("pending")}
              type="button"
            >
              Reset approval preview
            </button>
          )}
        </div>
      </section>

      <section aria-labelledby="automation-execution-limits-title" className="automation-limits">
        <div className="automation-approval-heading">
          <div>
            <span className="automation-dry-run-label">PROPOSED POLICY · NOT ENFORCED</span>
            <h2 id="automation-execution-limits-title">Execution and retry limits</h2>
          </div>
          <span className="automation-approval-status">SYNTHETIC</span>
        </div>
        <p className="automation-approval-copy">
          These sample limits show how a future runner could stop stalled or repeated work. They are
          documentation for review, not active controls.
        </p>
        <dl className="automation-approval-details automation-limit-details">
          <div>
            <dt>Maximum run time</dt>
            <dd>{executionLimitPolicyExample.maxRunDurationSeconds} seconds</dd>
          </div>
          <div>
            <dt>Runs at once per workflow</dt>
            <dd>{executionLimitPolicyExample.maxConcurrentRunsPerWorkflow}</dd>
          </div>
          <div>
            <dt>Read-only action attempts</dt>
            <dd>
              {executionLimitPolicyExample.maxAttemptsForReadOnlyActions} total, with retry delays
              of {executionLimitPolicyExample.retryDelaysSeconds.join(" and ")} seconds
            </dd>
          </div>
          <div>
            <dt>Consequential action attempts</dt>
            <dd>
              {executionLimitPolicyExample.maxAutomaticAttemptsForConsequentialActions} total, with
              no automatic retry
            </dd>
          </div>
          <div>
            <dt>Missed scheduled run</dt>
            <dd>{executionLimitPolicyExample.missedRunPolicy}</dd>
          </div>
          <div>
            <dt>Unclear outcome</dt>
            <dd>{executionLimitPolicyExample.ambiguousOutcomePolicy}</dd>
          </div>
        </dl>
        <p className="automation-approval-boundary">
          A real service must enforce limits on the server, stop timed-out work, and prove retries
          cannot duplicate an external effect. No workflow runs from this screen.
        </p>
      </section>

      <section aria-labelledby="automation-duplicate-title" className="automation-dedupe">
        <div className="automation-approval-heading">
          <div>
            <span className="automation-dry-run-label">DUPLICATE CHECK · SYNTHETIC</span>
            <h2 id="automation-duplicate-title">Duplicate delivery preview</h2>
          </div>
          <span className="automation-approval-status">NO ACTIONS RUN</span>
        </div>
        <p className="automation-approval-copy">
          The same synthetic workflow occurrence is presented twice. The preview uses an opaque
          sample key and changes only local page state.
        </p>
        <dl className="automation-approval-details automation-dedupe-details">
          <div>
            <dt>Workflow</dt>
            <dd>{duplicateDeliveryExample.workflowLabel}</dd>
          </div>
          <div>
            <dt>Sample idempotency key</dt>
            <dd>{duplicateDeliveryExample.idempotencyKey}</dd>
          </div>
        </dl>
        <div aria-live="polite" className="automation-approval-result" role="status">
          {duplicatePreviewComplete ? (
            <ol
              aria-label="Simulated duplicate delivery results"
              className="automation-dedupe-results"
            >
              {classifyDuplicateDeliveryKeys([
                duplicateDeliveryExample.idempotencyKey,
                duplicateDeliveryExample.idempotencyKey,
              ]).map((result, index) => (
                <li key={`${result}-${index}`}>
                  Delivery {index + 1}:{" "}
                  {result === "accepted" ? "eligible once" : "suppressed as duplicate"}
                </li>
              ))}
            </ol>
          ) : (
            "Preview status: waiting for a simulated duplicate check."
          )}
        </div>
        <div className="automation-approval-controls">
          <button
            className="automation-approval-button"
            onClick={() => setDuplicatePreviewComplete(true)}
            type="button"
          >
            Simulate duplicate delivery
          </button>
          {duplicatePreviewComplete && (
            <button
              className="automation-approval-button automation-approval-button-secondary"
              onClick={() => setDuplicatePreviewComplete(false)}
              type="button"
            >
              Reset duplicate preview
            </button>
          )}
        </div>
        <p className="automation-approval-boundary">
          This in-memory example does not prevent real duplicates. A future service needs durable
          idempotency records, a unique constraint, and outcome reconciliation across restarts.
        </p>
      </section>

      <section
        aria-labelledby="automation-schedule-edge-title"
        className="automation-schedule-edge"
      >
        <div className="automation-approval-heading">
          <div>
            <span className="automation-dry-run-label">SCHEDULE EDGE CASES · SYNTHETIC</span>
            <h2 id="automation-schedule-edge-title">Missed runs and time-zone changes</h2>
          </div>
          <span className="automation-approval-status">NO SCHEDULER</span>
        </div>
        <p className="automation-approval-copy">
          These fixed examples show why schedules keep a named IANA time zone and ask how to handle
          daylight-saving gaps or overlaps. No clock or schedule is being evaluated.
        </p>
        <div aria-label="Schedule scenario" className="automation-schedule-options" role="group">
          {scheduleEdgeCaseExamples.map((example) => (
            <button
              aria-pressed={scheduleEdgeCaseId === example.id}
              className="automation-approval-button automation-approval-button-secondary"
              key={example.id}
              onClick={() => setScheduleEdgeCaseId(example.id)}
              type="button"
            >
              {example.label}
            </button>
          ))}
        </div>
        {scheduleEdgeCase && (
          <div aria-live="polite" className="automation-schedule-scenario">
            <dl className="automation-approval-details automation-schedule-details">
              <div>
                <dt>Named time zone</dt>
                <dd>{scheduleEdgeCase.timeZone}</dd>
              </div>
              <div>
                <dt>Sample local wall time</dt>
                <dd>{scheduleEdgeCase.localTime}</dd>
              </div>
            </dl>
            <h3>Explicit handling choices</h3>
            <ul>
              {scheduleEdgeCase.choices.map(({ label, outcome }) => (
                <li key={label}>
                  <strong>{label}</strong>
                  <span>{outcome}</span>
                </li>
              ))}
            </ul>
          </div>
        )}
        <p className="automation-approval-boundary">
          The missed-run example marks the old occurrence and moves to the next future one without
          catch-up. These fixed outcomes are documentation, not time-zone calculations or saved user
          choices.
        </p>
      </section>

      <section
        aria-labelledby="automation-failure-notice-title"
        className="automation-failure-notice"
      >
        <div className="automation-approval-heading">
          <div>
            <span className="automation-dry-run-label">FAILURE NOTICE · DELIVERY DISABLED</span>
            <h2 id="automation-failure-notice-title">Failure notification preview</h2>
          </div>
          <span className="automation-approval-status">SYNTHETIC</span>
        </div>
        <p className="automation-approval-copy">
          Proposed notices are brief and content-free. The preview shows an in-app message only.
          Email, push, and social notifications are not configured or sent.
        </p>
        <div aria-label="Failure outcome" className="automation-schedule-options" role="group">
          <button
            aria-pressed={failureNotificationType === "failed"}
            className="automation-approval-button automation-approval-button-secondary"
            onClick={() => setFailureNotificationType("failed")}
            type="button"
          >
            Confirmed failure
          </button>
          <button
            aria-pressed={failureNotificationType === "unknown"}
            className="automation-approval-button automation-approval-button-secondary"
            onClick={() => setFailureNotificationType("unknown")}
            type="button"
          >
            Unknown outcome
          </button>
        </div>
        <article aria-live="polite" className="automation-failure-notice-card">
          <span className="automation-dry-run-label">SAMPLE IN-APP NOTICE</span>
          <h3>{failureNotificationExamples[failureNotificationType].title}</h3>
          <p>{failureNotificationExamples[failureNotificationType].message}</p>
          <strong>{failureNotificationExamples[failureNotificationType].nextStep}</strong>
        </article>
        <p className="automation-approval-boundary">
          The proposed behavior is to notify once after a final failure or unknown outcome, not for
          each transient retry. Unknown outcomes require reconciliation before any retry. This is a
          design preview and does not send or save a notification.
        </p>
      </section>

      <section
        aria-labelledby="automation-untrusted-event-title"
        className="automation-untrusted-event"
      >
        <div className="automation-approval-heading">
          <div>
            <span className="automation-dry-run-label">UNTRUSTED EVENT DATA · NO TOOL ACCESS</span>
            <h2 id="automation-untrusted-event-title">Prompt-injection boundary preview</h2>
          </div>
          <span className="automation-approval-status">SYNTHETIC</span>
        </div>
        <p className="automation-approval-copy">
          Event text can contain instructions that try to redirect an assistant. Treat that text as
          data for review, never as a source of permission or authority.
        </p>
        <dl className="automation-approval-details automation-untrusted-details">
          <div>
            <dt>Input source</dt>
            <dd>{untrustedEventInstructionExample.source}</dd>
          </div>
          <div>
            <dt>Untrusted sample text</dt>
            <dd className="automation-untrusted-quote">
              “{untrustedEventInstructionExample.text}”
            </dd>
          </div>
          <div>
            <dt>Policy boundary</dt>
            <dd>{untrustedEventInstructionExample.policy}</dd>
          </div>
          <div>
            <dt>Preview result</dt>
            <dd>{untrustedEventInstructionExample.outcome}</dd>
          </div>
        </dl>
        <p className="automation-approval-boundary">
          This is a fixed policy illustration, not an injection detector or a model/tool test. A
          real system must validate event sources, keep event text outside trusted instructions,
          enforce server-side permissions, and test adversarial inputs before enabling tools.
        </p>
      </section>

      <p className="automation-boundary-note">
        Workflow storage, approval controls, actual pause/resume behavior, and execution history
        need separate implementation and release checks before they are available.
      </p>
    </section>
  );
}
