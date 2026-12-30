"use client";

import { useEffect, useState } from "react";

type CalendarEvent = {
  event_id: string;
  title: string;
  starts_at: string;
  ends_at: string;
  time_zone_id: "Etc/UTC";
  source_revision: number;
};
type CalendarDemo = {
  mode: "synthetic_demo";
  calendar_label: "A.R.C.H.I.E. sample calendar";
  source_label: "A.R.C.H.I.E. synthetic calendar fixture";
  time_zone_id: "Etc/UTC";
  events: CalendarEvent[];
  changes_applied: false;
};
type SessionResult = { bearer_token: string };

const apiBase = (
  process.env.NEXT_PUBLIC_ARCHIE_API_BASE_URL ?? "http://127.0.0.1:8000/api/v1"
).replace(/\/$/, "");

function formatUtcInstant(value: string): string {
  return new Intl.DateTimeFormat("en-US", {
    dateStyle: "medium",
    timeStyle: "short",
    timeZone: "UTC",
  }).format(new Date(value));
}

export default function CalendarDemoPanel({
  sessionToken,
  onSessionToken,
}: {
  sessionToken: string | null;
  onSessionToken: (token: string | null) => void;
}) {
  const [calendar, setCalendar] = useState<CalendarDemo | null>(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState("");

  async function loadCalendar(token: string, signal?: AbortSignal) {
    const response = await fetch(`${apiBase}/calendar/demo/events`, {
      headers: { Authorization: `Bearer ${token}` },
      signal,
    });
    if (!response.ok) throw new Error("The sample calendar is unavailable.");
    const result = (await response.json()) as CalendarDemo;
    if (
      result.mode !== "synthetic_demo" ||
      result.changes_applied !== false ||
      result.time_zone_id !== "Etc/UTC"
    ) {
      throw new Error("The calendar response did not identify a read-only synthetic sample.");
    }
    setCalendar(result);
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
        await loadCalendar(token, controller.signal);
      } catch {
        if (active) setError("The sample calendar could not be loaded from the local API.");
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

  async function refreshCalendar() {
    if (!sessionToken) return;
    setRefreshing(true);
    setError("");
    try {
      await loadCalendar(sessionToken);
    } catch {
      setError("The latest sample calendar is unavailable. No event was changed.");
    } finally {
      setRefreshing(false);
    }
  }

  return (
    <section aria-labelledby="calendar-demo-title" className="automation-page">
      <div className="automation-page-heading">
        <div>
          <div className="eyebrow">
            <span className="eyebrow-line" /> CALENDAR PREVIEW
          </div>
          <h1 id="calendar-demo-title">
            A schedule, <em>read clearly.</em>
          </h1>
          <p>Review fixed sample events with their source and time zone shown.</p>
        </div>
      </div>

      <section aria-label="Synthetic read-only calendar" className="task-demo-card">
        <div className="task-demo-banner" role="note">
          Synthetic demo only. No Google account or real calendar is connected. This view cannot
          create, edit, or delete events.
        </div>
        {loading && <p role="status">Loading the sample calendar…</p>}
        {error && (
          <p className="task-demo-error" role="alert">
            {error}
          </p>
        )}
        {calendar && (
          <>
            <div className="daily-plan-heading">
              <div>
                <span className="panel-kicker">READ ONLY · {calendar.time_zone_id}</span>
                <p>
                  {calendar.calendar_label} · {calendar.events.length} fixed sample events
                </p>
              </div>
              <button
                className="task-demo-button"
                disabled={refreshing}
                onClick={() => void refreshCalendar()}
                type="button"
              >
                {refreshing ? "Refreshing…" : "Refresh sample"}
              </button>
            </div>
            {calendar.events.length === 0 ? (
              <p role="status">No sample events are available.</p>
            ) : (
              <ul className="task-demo-list">
                {calendar.events.map((event) => (
                  <li className="task-demo-item" key={event.event_id}>
                    <div>
                      <span className="panel-kicker">SAMPLE EVENT</span>
                      <h2>{event.title}</h2>
                      <p>
                        <time dateTime={event.starts_at}>{formatUtcInstant(event.starts_at)}</time>
                        {" – "}
                        <time dateTime={event.ends_at}>{formatUtcInstant(event.ends_at)}</time>
                        {" UTC"}
                      </p>
                      <p className="source-attribution">
                        Source: {calendar.source_label} · record {event.event_id} · revision{" "}
                        {event.source_revision}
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
        These events are fixed examples, not your appointments. No external calendar service was
        contacted, and this preview makes no changes.
      </p>
    </section>
  );
}
