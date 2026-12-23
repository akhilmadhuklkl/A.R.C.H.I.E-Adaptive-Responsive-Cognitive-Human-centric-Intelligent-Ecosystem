"use client";

import { useCallback, useEffect, useState } from "react";

type Readiness = {
  status?: string;
  scope?: string;
  checks?: { inference?: string; database?: string };
};
type ApiStatus = { readiness?: Readiness };

const apiBase = (
  process.env.NEXT_PUBLIC_ARCHIE_API_BASE_URL ?? "http://127.0.0.1:8000/api/v1"
).replace(/\/$/, "");

export default function SettingsPanel({
  onBack,
  onSessionEnded,
  sessionToken,
}: {
  onBack: () => void;
  onSessionEnded: () => void;
  sessionToken: string | null;
}) {
  const [readiness, setReadiness] = useState<Readiness | null>(null);
  const [checking, setChecking] = useState(true);
  const [endingSession, setEndingSession] = useState(false);
  const [sessionMessage, setSessionMessage] = useState("");
  const [sessionError, setSessionError] = useState("");

  const checkStatus = useCallback(async () => {
    setChecking(true);
    try {
      const response = await fetch(`${apiBase}/status`, { cache: "no-store" });
      const data = response.ok ? ((await response.json()) as ApiStatus) : null;
      setReadiness(data?.readiness ?? null);
    } catch {
      setReadiness(null);
    } finally {
      setChecking(false);
    }
  }, []);

  async function endSession() {
    setSessionMessage("");
    setSessionError("");
    if (!sessionToken) {
      setSessionMessage("There is no active browser session to end.");
      return;
    }
    setEndingSession(true);
    try {
      const response = await fetch(`${apiBase}/sessions/current`, {
        method: "DELETE",
        headers: { Authorization: `Bearer ${sessionToken}` },
      });
      if (response.status === 401) {
        onSessionEnded();
        setSessionMessage(
          "The session had already expired or been revoked. Its local context was cleared.",
        );
        return;
      }
      if (!response.ok) {
        let message = "The local session could not be ended.";
        try {
          const body = (await response.json()) as { error?: { message?: string } };
          message = body.error?.message ?? message;
        } catch {
          // Keep the fixed, safe message when the server does not return its error envelope.
        }
        throw new Error(message);
      }
      onSessionEnded();
      setSessionMessage(
        "The local session ended, and its active conversation context was cleared.",
      );
    } catch (cause) {
      setSessionError(
        cause instanceof Error ? cause.message : "The local session could not be ended.",
      );
    } finally {
      setEndingSession(false);
    }
  }

  useEffect(() => {
    let active = true;
    fetch(`${apiBase}/status`, { cache: "no-store" })
      .then(async (response) => {
        const data = response.ok ? ((await response.json()) as ApiStatus) : null;
        if (active) setReadiness(data?.readiness ?? null);
      })
      .catch(() => {
        if (active) setReadiness(null);
      })
      .finally(() => {
        if (active) setChecking(false);
      });
    return () => {
      active = false;
    };
  }, []);

  const inferenceLabel =
    readiness?.checks?.inference === "configured_unverified"
      ? "Configured, readiness unverified"
      : readiness?.checks?.inference === "not_configured"
        ? "Not configured"
        : "Unknown";

  return (
    <section aria-labelledby="settings-title" className="settings-page">
      <div className="settings-page-heading">
        <div>
          <div className="eyebrow">
            <span className="eyebrow-line" />
            YOUR CONTROL PANEL
          </div>
          <h1 id="settings-title">
            Settings <em>&amp; privacy.</em>
          </h1>
          <p>
            See what this local build is connected to and how it handles the conversation you start
            here.
          </p>
        </div>
        <button className="quiet-button" onClick={() => void checkStatus()} type="button">
          {checking ? "Checking…" : "Refresh status"}
        </button>
      </div>

      <section aria-labelledby="local-status-title" className="settings-card">
        <div className="settings-card-heading">
          <div>
            <div className="panel-kicker">SERVICE STATUS</div>
            <h2 id="local-status-title">Local setup</h2>
          </div>
          <span
            className={`settings-status-pill ${readiness?.status === "ready" ? "settings-status-ready" : ""}`}
          >
            {checking
              ? "CHECKING"
              : readiness?.status === "ready"
                ? "API RESPONDING"
                : "API UNAVAILABLE"}
          </span>
        </div>
        <dl className="settings-detail-list">
          <div>
            <dt>Local inference</dt>
            <dd>{inferenceLabel}</dd>
          </div>
          <div>
            <dt>Conversation route</dt>
            <dd>Offline local route</dd>
          </div>
          <div>
            <dt>Hosted fallback</dt>
            <dd>Not configured</dd>
          </div>
          <div>
            <dt>Tool actions</dt>
            <dd>Not enabled in this build</dd>
          </div>
        </dl>
        <p className="settings-explanation">
          The API status reports process readiness. It does not confirm that Ollama or a model is
          reachable, and it does not verify whole-device offline operation.
        </p>
      </section>

      <section aria-labelledby="privacy-title" className="settings-card">
        <div className="settings-card-heading">
          <div>
            <div className="panel-kicker">DATA HANDLING</div>
            <h2 id="privacy-title">Your conversation stays temporary</h2>
          </div>
          <span aria-hidden="true" className="privacy-lock">
            ⌑
          </span>
        </div>
        <ul className="privacy-points">
          <li>
            The browser keeps the temporary session token, conversation titles, and visible messages
            in page memory.
          </li>
          <li>
            Prompts and responses are not written to localStorage or IndexedDB. Refreshing or
            closing the page clears the visible conversation list.
          </li>
          <li>
            The API holds active conversation context in process memory until reset, expiry, or API
            restart.
          </li>
          <li>No hosted route, connected social account, or external action is configured here.</li>
        </ul>
        <div className="settings-actions">
          <button className="quiet-button" onClick={onBack} type="button">
            Open conversation controls
          </button>
          <span>Reset clears the selected active conversation through the local API.</span>
        </div>
        <div className="settings-session-actions">
          <div>
            <strong>
              {sessionToken ? "A temporary browser session is active" : "No active browser session"}
            </strong>
            <span>The bearer token stays in page memory and is never shown here.</span>
          </div>
          <button
            className="quiet-button"
            disabled={endingSession || !sessionToken}
            onClick={() => void endSession()}
            type="button"
          >
            {endingSession ? "Ending session…" : "End local session"}
          </button>
        </div>
        {sessionError && (
          <p className="conversation-error" role="alert">
            {sessionError}
          </p>
        )}
        {sessionMessage && (
          <p className="conversation-notice" role="status">
            {sessionMessage}
          </p>
        )}
      </section>
    </section>
  );
}
