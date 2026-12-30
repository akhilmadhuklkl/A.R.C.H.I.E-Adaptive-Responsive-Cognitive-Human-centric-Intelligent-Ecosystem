"use client";

import { useEffect, useState } from "react";

type ReminderTaskOption = { task_id: string; title: string };
type ReminderScheduleOption = {
  schedule_id: string;
  label: string;
  delay_minutes: number;
};
type DemoReminder = {
  reminder_id: string;
  task_id: string;
  task_title: string;
  schedule_id: string;
  schedule_label: string;
  delay_minutes: number;
  revision: number;
  status: "confirmed";
};
type ReminderList = {
  mode: "synthetic_demo";
  revision: number;
  tasks: ReminderTaskOption[];
  schedules: ReminderScheduleOption[];
  reminders: DemoReminder[];
};
type ReminderDraft = {
  draft_id: string;
  task_id: string;
  task_title: string;
  schedule_id: string;
  schedule_label: string;
  delay_minutes: number;
  expected_revision: number;
};
type SessionResult = { bearer_token: string };

const apiBase = (
  process.env.NEXT_PUBLIC_ARCHIE_API_BASE_URL ?? "http://127.0.0.1:8000/api/v1"
).replace(/\/$/, "");

export default function ReminderDemoPanel({
  sessionToken,
  onSessionToken,
}: {
  sessionToken: string | null;
  onSessionToken: (token: string | null) => void;
}) {
  const [list, setList] = useState<ReminderList | null>(null);
  const [taskId, setTaskId] = useState("sample-review-outline");
  const [scheduleId, setScheduleId] = useState("in-15-minutes");
  const [draft, setDraft] = useState<ReminderDraft | null>(null);
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");

  async function loadReminders(token: string, signal?: AbortSignal) {
    const response = await fetch(`${apiBase}/reminders/demo`, {
      headers: { Authorization: `Bearer ${token}` },
      signal,
    });
    if (!response.ok) throw new Error("The synthetic reminder demo is unavailable.");
    const result = (await response.json()) as ReminderList;
    if (result.mode !== "synthetic_demo")
      throw new Error("The reminder response did not identify demo data.");
    setList(result);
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
        await loadReminders(token, controller.signal);
      } catch {
        if (active)
          setError("The local reminder demo could not be loaded. Check that the API is running.");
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

  async function prepareReminder() {
    if (!sessionToken || !list) return;
    setBusy(true);
    setError("");
    setNotice("");
    try {
      const response = await fetch(`${apiBase}/reminders/demo/drafts`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${sessionToken}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          task_id: taskId,
          schedule_id: scheduleId,
          expected_revision: list.revision,
        }),
      });
      if (response.status === 409) {
        await loadReminders(sessionToken);
        setError("The sample list changed. Review the latest choices and prepare again.");
        return;
      }
      if (!response.ok) throw new Error("The sample reminder preview could not be prepared.");
      setDraft((await response.json()) as ReminderDraft);
    } catch {
      setError("The preview could not be prepared. No sample reminder was created.");
    } finally {
      setBusy(false);
    }
  }

  async function confirmReminder() {
    if (!sessionToken || !draft) return;
    setBusy(true);
    setError("");
    setNotice("");
    try {
      const response = await fetch(`${apiBase}/reminders/demo/confirm`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${sessionToken}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          draft_id: draft.draft_id,
          expected_revision: draft.expected_revision,
        }),
      });
      if (response.status === 409) {
        setDraft(null);
        await loadReminders(sessionToken);
        setError("This preview is out of date or already confirmed. Review the latest list.");
        return;
      }
      if (!response.ok) throw new Error("The sample reminder could not be confirmed.");
      const created = (await response.json()) as DemoReminder;
      setList((current) =>
        current
          ? { ...current, revision: created.revision, reminders: [...current.reminders, created] }
          : current,
      );
      setDraft(null);
      setNotice(
        "The sample reminder was confirmed in temporary memory. No notification was scheduled.",
      );
    } catch {
      setDraft(null);
      setError("The confirmation result is unknown. Review the sample list before trying again.");
    } finally {
      setBusy(false);
    }
  }

  async function refreshList() {
    if (!sessionToken) return;
    setBusy(true);
    setError("");
    setNotice("");
    try {
      await loadReminders(sessionToken);
      setDraft(null);
    } catch {
      setError(
        "The latest sample list is unavailable. Do not retry an uncertain confirmation yet.",
      );
    } finally {
      setBusy(false);
    }
  }

  return (
    <section aria-labelledby="reminder-demo-title" className="automation-page">
      <div className="automation-page-heading">
        <div>
          <div className="eyebrow">
            <span className="eyebrow-line" /> REMINDER WORKFLOW PREVIEW
          </div>
          <h1 id="reminder-demo-title">
            A reminder, <em>with a review.</em>
          </h1>
          <p>Choose fixed sample options, review the exact reminder, then confirm the preview.</p>
        </div>
      </div>

      <section aria-label="Synthetic reminder demo" className="task-demo-card">
        <div className="task-demo-banner" role="note">
          Synthetic demo only. It accepts fixed sample tasks and relative delays. Confirmed samples
          live only in temporary API memory. No browser or operating-system notification is
          scheduled. Do not enter or use personal reminder information here.
        </div>
        {loading && <p role="status">Loading sample reminder options…</p>}
        {error && (
          <p className="task-demo-error" role="alert">
            {error}
          </p>
        )}
        {notice && <p role="status">{notice}</p>}
        {!loading && list && (
          <>
            {!draft && (
              <div className="reminder-demo-form">
                <label className="reminder-demo-field">
                  <span>Sample task</span>
                  <select
                    className="reminder-demo-select"
                    onChange={(event) => setTaskId(event.target.value)}
                    value={taskId}
                  >
                    {list.tasks.map((task) => (
                      <option key={task.task_id} value={task.task_id}>
                        {task.title}
                      </option>
                    ))}
                  </select>
                </label>
                <label className="reminder-demo-field">
                  <span>Relative schedule</span>
                  <select
                    className="reminder-demo-select"
                    onChange={(event) => setScheduleId(event.target.value)}
                    value={scheduleId}
                  >
                    {list.schedules.map((schedule) => (
                      <option key={schedule.schedule_id} value={schedule.schedule_id}>
                        {schedule.label}
                      </option>
                    ))}
                  </select>
                </label>
                <button
                  className="task-demo-button"
                  disabled={busy}
                  onClick={() => void prepareReminder()}
                  type="button"
                >
                  {busy ? "Preparing…" : "Review reminder"}
                </button>
              </div>
            )}
            {draft && (
              <div aria-labelledby="reminder-preview-title" className="reminder-demo-preview">
                <span className="panel-kicker">PLEASE REVIEW</span>
                <h2 id="reminder-preview-title">Confirm this sample reminder?</h2>
                <p>
                  Reminder for <strong>{draft.task_title}</strong>{" "}
                  {draft.schedule_label.toLowerCase()}.
                </p>
                <div className="reminder-demo-actions">
                  <button
                    className="task-demo-button"
                    disabled={busy}
                    onClick={() => void confirmReminder()}
                    type="button"
                  >
                    {busy ? "Confirming…" : "Confirm sample reminder"}
                  </button>
                  <button
                    className="task-demo-button reminder-demo-cancel"
                    disabled={busy}
                    onClick={() => setDraft(null)}
                    type="button"
                  >
                    Cancel preview
                  </button>
                </div>
              </div>
            )}
            <div className="reminder-demo-list-heading">
              <h2>Confirmed sample reminders</h2>
              <div>
                <span>{list.reminders.length} temporary</span>
                <button
                  className="task-demo-button reminder-demo-refresh"
                  disabled={busy}
                  onClick={() => void refreshList()}
                  type="button"
                >
                  Refresh sample list
                </button>
              </div>
            </div>
            {list.reminders.length === 0 ? (
              <p role="status">No sample reminders have been confirmed in this session.</p>
            ) : (
              <ul className="task-demo-list">
                {list.reminders.map((reminder) => (
                  <li className="task-demo-item" key={reminder.reminder_id}>
                    <div>
                      <span className="panel-kicker">CONFIRMED SAMPLE</span>
                      <h2>{reminder.task_title}</h2>
                      <p>
                        {reminder.schedule_label} · Temporary revision {reminder.revision}
                      </p>
                    </div>
                  </li>
                ))}
              </ul>
            )}
          </>
        )}
      </section>
      <p className="automation-boundary-note">
        This preview uses a separate, temporary API memory store. It does not persist personal data,
        deliver notifications, or connect to a calendar or external service. Retention, recurrence,
        time zones, notification permission, and recovery remain future work.
      </p>
    </section>
  );
}
