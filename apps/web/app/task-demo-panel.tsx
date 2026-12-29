"use client";

import { useEffect, useState } from "react";

type DemoTask = {
  task_id: string;
  title: string;
  status: "active" | "completed";
  revision: number;
};
type DemoTaskList = { mode: "synthetic_demo"; tasks: DemoTask[] };
type SessionResult = { bearer_token: string };

const apiBase = (
  process.env.NEXT_PUBLIC_ARCHIE_API_BASE_URL ?? "http://127.0.0.1:8000/api/v1"
).replace(/\/$/, "");

export default function TaskDemoPanel({
  sessionToken,
  onSessionToken,
}: {
  sessionToken: string | null;
  onSessionToken: (token: string | null) => void;
}) {
  const [tasks, setTasks] = useState<DemoTask[]>([]);
  const [busyTask, setBusyTask] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  async function loadTasks(token: string, signal?: AbortSignal) {
    const response = await fetch(`${apiBase}/tasks/demo`, {
      headers: { Authorization: `Bearer ${token}` },
      signal,
    });
    if (!response.ok) throw new Error("The synthetic task demo is unavailable.");
    const result = (await response.json()) as DemoTaskList;
    if (result.mode !== "synthetic_demo")
      throw new Error("The task response did not identify demo data.");
    setTasks(result.tasks);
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
        await loadTasks(token, controller.signal);
      } catch {
        if (active)
          setError("The local task demo could not be loaded. Check that the API is running.");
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

  async function toggleTask(task: DemoTask) {
    if (!sessionToken) return;
    setBusyTask(task.task_id);
    setError("");
    try {
      const response = await fetch(`${apiBase}/tasks/demo/${task.task_id}/status`, {
        method: "PATCH",
        headers: {
          Authorization: `Bearer ${sessionToken}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          status: task.status === "active" ? "completed" : "active",
          expected_revision: task.revision,
        }),
      });
      if (response.status === 409) {
        await loadTasks(sessionToken);
        setError("That sample changed in another request. The latest sample list is shown.");
        return;
      }
      if (!response.ok) throw new Error("The sample task could not be updated.");
      const updated = (await response.json()) as DemoTask;
      setTasks((current) =>
        current.map((item) => (item.task_id === updated.task_id ? updated : item)),
      );
    } catch {
      setError("The sample task update did not complete. No save is claimed.");
    } finally {
      setBusyTask(null);
    }
  }

  return (
    <section aria-labelledby="task-demo-title" className="automation-page">
      <div className="automation-page-heading">
        <div>
          <div className="eyebrow">
            <span className="eyebrow-line" />
            TASK WORKFLOW PREVIEW
          </div>
          <h1 id="task-demo-title">
            A small step, <em>in view.</em>
          </h1>
          <p>Read sample tasks and mark one complete or active to exercise the local workflow.</p>
        </div>
      </div>

      <section aria-label="Synthetic task demo" className="task-demo-card">
        <div className="task-demo-banner" role="note">
          Synthetic demo only. These fixed examples are temporary and reset when the local API
          session ends. Do not enter or use personal task information here.
        </div>
        {loading && <p role="status">Loading sample tasks…</p>}
        {error && (
          <p className="task-demo-error" role="alert">
            {error}
          </p>
        )}
        {!loading && !error && tasks.length === 0 && (
          <p role="status">No sample tasks are available.</p>
        )}
        <ul className="task-demo-list">
          {tasks.map((task) => (
            <li className="task-demo-item" key={task.task_id}>
              <div>
                <span className="panel-kicker">
                  {task.status === "completed" ? "COMPLETE" : "ACTIVE"}
                </span>
                <h2>{task.title}</h2>
                <p>Sample revision {task.revision}</p>
              </div>
              <button
                className="task-demo-button"
                disabled={busyTask !== null}
                onClick={() => void toggleTask(task)}
                type="button"
              >
                {busyTask === task.task_id
                  ? "Updating…"
                  : task.status === "active"
                    ? "Mark complete"
                    : "Reopen sample"}
              </button>
            </li>
          ))}
        </ul>
      </section>
      <p className="automation-boundary-note">
        This preview stores only fixed sample records in temporary API memory. It does not create
        custom tasks, reminders, notifications, persistent storage, backups, or external sync.
      </p>
    </section>
  );
}
