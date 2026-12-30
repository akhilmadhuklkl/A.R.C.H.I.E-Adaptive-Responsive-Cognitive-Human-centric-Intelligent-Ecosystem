"use client";

import { useEffect, useState } from "react";

type PlannedTask = {
  task_id: string;
  title: string;
  source_label: string;
  sequence: number;
  source_revision: number;
  reason: string;
};
type PlannedReminder = {
  reminder_id: string;
  task_title: string;
  source_label: string;
  schedule_label: string;
  delay_minutes: number;
  source_revision: number;
};
type DailyPlan = {
  mode: "synthetic_demo";
  planning_method: "fixed_sample_order";
  tasks: PlannedTask[];
  completed_sample_count: number;
  reminders: PlannedReminder[];
  reminder_note: string;
  changes_applied: false;
};
type SessionResult = { bearer_token: string };

const apiBase = (
  process.env.NEXT_PUBLIC_ARCHIE_API_BASE_URL ?? "http://127.0.0.1:8000/api/v1"
).replace(/\/$/, "");

export default function DailyPlanDemoPanel({
  sessionToken,
  onSessionToken,
}: {
  sessionToken: string | null;
  onSessionToken: (token: string | null) => void;
}) {
  const [plan, setPlan] = useState<DailyPlan | null>(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState("");

  async function loadPlan(token: string, signal?: AbortSignal) {
    const response = await fetch(`${apiBase}/planning/demo/daily`, {
      headers: { Authorization: `Bearer ${token}` },
      signal,
    });
    if (!response.ok) throw new Error("The sample planning preview is unavailable.");
    const result = (await response.json()) as DailyPlan;
    if (result.mode !== "synthetic_demo" || result.changes_applied !== false)
      throw new Error("The planning response did not identify a read-only sample proposal.");
    setPlan(result);
  }

  useEffect(() => {
    const controller = new AbortController();
    let active = true;
    async function start() {
      try {
        let token = sessionToken;
        if (!token) {
          const response = await fetch(`${apiBase}/sessions`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: "{}",
            signal: controller.signal,
          });
          if (!response.ok) throw new Error("The local demo session could not be created.");
          token = ((await response.json()) as SessionResult).bearer_token;
          onSessionToken(token);
        }
        await loadPlan(token, controller.signal);
      } catch {
        if (active)
          setError(
            "The daily plan preview could not be loaded. Check that the local API is running.",
          );
      } finally {
        if (active) setLoading(false);
      }
    }
    void start();
    return () => {
      active = false;
      controller.abort();
    };
  }, [onSessionToken, sessionToken]);

  async function refreshPlan() {
    if (!sessionToken) return;
    setRefreshing(true);
    setError("");
    try {
      await loadPlan(sessionToken);
    } catch {
      setError("The latest sample plan is unavailable. No task or reminder was changed.");
    } finally {
      setRefreshing(false);
    }
  }

  return (
    <section aria-labelledby="daily-plan-title" className="automation-page">
      <div className="automation-page-heading">
        <div>
          <div className="eyebrow">
            <span className="eyebrow-line" /> DAILY PLAN PREVIEW
          </div>
          <h1 id="daily-plan-title">
            A day with a <em>clear next step.</em>
          </h1>
          <p>Review a simple proposal built from the session’s fixed sample tasks and reminders.</p>
        </div>
      </div>

      <section aria-label="Synthetic daily plan" className="task-demo-card">
        <div className="task-demo-banner" role="note">
          Synthetic demo only. The plan uses fixed sample records and a fixed display order. It does
          not infer personal priorities, set due times, or change any task or reminder.
        </div>
        {loading && <p role="status">Preparing the sample plan…</p>}
        {error && (
          <p className="task-demo-error" role="alert">
            {error}
          </p>
        )}
        {plan && (
          <>
            <div className="daily-plan-heading">
              <div>
                <span className="panel-kicker">PROPOSAL ONLY</span>
                <p>
                  {plan.tasks.length} active sample task{plan.tasks.length === 1 ? "" : "s"} in the
                  fixed demo order. {plan.completed_sample_count} completed sample task
                  {plan.completed_sample_count === 1 ? " is" : "s are"} left out.
                </p>
              </div>
              <button
                className="task-demo-button"
                disabled={refreshing}
                onClick={() => void refreshPlan()}
                type="button"
              >
                {refreshing ? "Refreshing…" : "Refresh proposal"}
              </button>
            </div>
            {plan.tasks.length === 0 ? (
              <p role="status">No active sample tasks are available for this proposal.</p>
            ) : (
              <ol className="daily-plan-list">
                {plan.tasks.map((task) => (
                  <li className="daily-plan-item" key={task.task_id}>
                    <span aria-hidden="true" className="daily-plan-number">
                      {String(task.sequence).padStart(2, "0")}
                    </span>
                    <div>
                      <h2>{task.title}</h2>
                      <p>{task.reason}</p>
                      <p className="source-attribution">
                        Source: {task.source_label} · record {task.task_id} · revision{" "}
                        {task.source_revision}
                      </p>
                    </div>
                  </li>
                ))}
              </ol>
            )}
            <div className="reminder-demo-list-heading">
              <h2>Reminder references</h2>
              <span>{plan.reminders.length} temporary</span>
            </div>
            {plan.reminders.length === 0 ? (
              <p role="status">No confirmed sample reminders are available.</p>
            ) : (
              <ul className="task-demo-list">
                {plan.reminders.map((reminder) => (
                  <li className="task-demo-item" key={reminder.reminder_id}>
                    <div>
                      <span className="panel-kicker">REFERENCE ONLY</span>
                      <h2>{reminder.task_title}</h2>
                      <p>
                        {reminder.schedule_label} · Temporary revision {reminder.source_revision}
                      </p>
                      <p className="source-attribution">
                        Source: {reminder.source_label} · record {reminder.reminder_id} · revision{" "}
                        {reminder.source_revision}
                      </p>
                    </div>
                  </li>
                ))}
              </ul>
            )}
            <p className="daily-plan-reminder-note">{plan.reminder_note}</p>
          </>
        )}
      </section>
      <p className="automation-boundary-note">
        This view is read-only. It does not call a model, connect to an external service, move
        tasks, or schedule notifications. Task priorities, time zones, working hours, and real
        personal planning remain outside this synthetic preview.
      </p>
    </section>
  );
}
