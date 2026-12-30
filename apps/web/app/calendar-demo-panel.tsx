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

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function isUtcInstant(value: unknown): value is string {
  if (
    typeof value !== "string" ||
    !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,3})?Z$/.test(value)
  ) {
    return false;
  }
  const parsed = Date.parse(value);
  return (
    Number.isFinite(parsed) && new Date(parsed).toISOString().slice(0, 19) === value.slice(0, 19)
  );
}

function parseCalendarDemo(value: unknown): CalendarDemo {
  if (
    !isRecord(value) ||
    value.mode !== "synthetic_demo" ||
    value.calendar_label !== "A.R.C.H.I.E. sample calendar" ||
    value.source_label !== "A.R.C.H.I.E. synthetic calendar fixture" ||
    value.time_zone_id !== "Etc/UTC" ||
    value.changes_applied !== false ||
    !Array.isArray(value.events) ||
    value.events.length > 100
  ) {
    throw new Error("The calendar response was not a valid synthetic sample.");
  }

  const seenIds = new Set<string>();
  for (const event of value.events) {
    if (
      !isRecord(event) ||
      typeof event.event_id !== "string" ||
      !/^[a-z0-9-]{1,80}$/.test(event.event_id) ||
      seenIds.has(event.event_id) ||
      typeof event.title !== "string" ||
      event.title.trim().length === 0 ||
      event.title.length > 200 ||
      !isUtcInstant(event.starts_at) ||
      !isUtcInstant(event.ends_at) ||
      Date.parse(event.ends_at) <= Date.parse(event.starts_at) ||
      event.time_zone_id !== "Etc/UTC" ||
      !Number.isInteger(event.source_revision) ||
      (event.source_revision as number) < 1
    ) {
      throw new Error("The calendar response was not a valid synthetic sample.");
    }
    seenIds.add(event.event_id);
  }

  return value as CalendarDemo;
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
    const result = parseCalendarDemo(await response.json());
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
