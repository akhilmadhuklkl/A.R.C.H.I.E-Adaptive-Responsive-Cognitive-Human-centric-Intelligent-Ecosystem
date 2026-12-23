"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import type { FormEvent } from "react";

type ChatMessage = { id: string; role: "user" | "assistant"; content: string };
type SessionResult = { bearer_token: string };
type ConversationResult = { conversation_id: string };
type TurnResult = {
  content: string;
  model: string;
  context_truncated: boolean;
  metadata: { requested_route_mode: string } | null;
};
type ApiStatus = { readiness?: { status?: string; checks?: { inference?: string } } };

const apiBase = (
  process.env.NEXT_PUBLIC_ARCHIE_API_BASE_URL ?? "http://127.0.0.1:8000/api/v1"
).replace(/\/$/, "");

async function readError(response: Response): Promise<string> {
  try {
    const body = (await response.json()) as { error?: { message?: string }; detail?: string };
    return (
      body.error?.message ?? body.detail ?? "The local assistant could not complete that request."
    );
  } catch {
    return "The local assistant could not complete that request.";
  }
}

export default function ConversationPanel() {
  const [apiReady, setApiReady] = useState<boolean | null>(null);
  const [inferenceState, setInferenceState] = useState<string | null>(null);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [draft, setDraft] = useState("");
  const [sessionToken, setSessionToken] = useState<string | null>(null);
  const [conversationId, setConversationId] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");
  const bottomRef = useRef<HTMLDivElement>(null);
  const activity = busy
    ? "Waiting for local response"
    : error
      ? "Request needs attention"
      : apiReady === null
        ? "Checking local API"
        : !apiReady
          ? "Local API unavailable"
          : inferenceState === "not_configured"
            ? "Local inference needs setup"
            : messages.some((message) => message.role === "assistant")
              ? "Response complete"
              : "Ready for a prompt";

  const checkApi = useCallback(async () => {
    try {
      const response = await fetch(`${apiBase}/status`, { cache: "no-store" });
      const status = response.ok ? ((await response.json()) as ApiStatus) : null;
      setApiReady(status?.readiness?.status === "ready");
      setInferenceState(status?.readiness?.checks?.inference ?? null);
    } catch {
      setApiReady(false);
      setInferenceState(null);
    }
  }, []);

  useEffect(() => {
    let active = true;
    fetch(`${apiBase}/status`, { cache: "no-store" })
      .then(async (response) => {
        const status = response.ok ? ((await response.json()) as ApiStatus) : null;
        if (active) {
          setApiReady(status?.readiness?.status === "ready");
          setInferenceState(status?.readiness?.checks?.inference ?? null);
        }
      })
      .catch(() => {
        if (active) {
          setApiReady(false);
          setInferenceState(null);
        }
      });
    return () => {
      active = false;
    };
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ block: "end", behavior: "smooth" });
  }, [messages, busy]);

  async function getSession(): Promise<string> {
    if (sessionToken) return sessionToken;
    const response = await fetch(`${apiBase}/sessions`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: "{}",
    });
    if (!response.ok) throw new Error(await readError(response));
    const created = (await response.json()) as SessionResult;
    setSessionToken(created.bearer_token);
    return created.bearer_token;
  }

  async function getConversation(token: string): Promise<string> {
    if (conversationId) return conversationId;
    const response = await fetch(`${apiBase}/conversations`, {
      method: "POST",
      headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
      body: "{}",
    });
    if (!response.ok) throw new Error(await readError(response));
    const created = (await response.json()) as ConversationResult;
    setConversationId(created.conversation_id);
    return created.conversation_id;
  }

  async function sendMessage(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const prompt = draft.trim();
    if (!prompt || busy) return;
    setDraft("");
    setError("");
    setNotice("");
    setMessages((current) => [
      ...current,
      { id: crypto.randomUUID(), role: "user", content: prompt },
    ]);
    setBusy(true);
    try {
      const token = await getSession();
      const conversation = await getConversation(token);
      const response = await fetch(
        `${apiBase}/conversations/${encodeURIComponent(conversation)}/responses`,
        {
          method: "POST",
          headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
          body: JSON.stringify({
            prompt,
            route_mode: "offline_local",
            stream: false,
            client_request_id: crypto.randomUUID(),
          }),
        },
      );
      if (!response.ok) throw new Error(await readError(response));
      const result = (await response.json()) as TurnResult;
      setMessages((current) => [
        ...current,
        { id: crypto.randomUUID(), role: "assistant", content: result.content },
      ]);
      setNotice(
        `${result.model} · local route${result.context_truncated ? " · earlier context was shortened" : ""}`,
      );
    } catch (cause) {
      const message =
        cause instanceof Error
          ? cause.message
          : "The local assistant could not complete that request.";
      setError(message);
      if (message.toLowerCase().includes("session") || message.includes("401")) {
        setSessionToken(null);
        setConversationId(null);
      }
    } finally {
      setBusy(false);
    }
  }

  async function resetConversation() {
    setError("");
    setNotice("");
    if (sessionToken && conversationId) {
      try {
        const response = await fetch(
          `${apiBase}/conversations/${encodeURIComponent(conversationId)}`,
          {
            method: "DELETE",
            headers: { Authorization: `Bearer ${sessionToken}` },
          },
        );
        if (!response.ok && response.status !== 404) throw new Error(await readError(response));
      } catch (cause) {
        setError(
          cause instanceof Error
            ? cause.message
            : "The conversation could not be reset on the local API.",
        );
        return;
      }
    }
    setMessages([]);
    setConversationId(null);
    setNotice("The active conversation was reset.");
  }

  return (
    <section aria-labelledby="conversation-heading" className="conversation-panel">
      <div className="conversation-panel-heading">
        <div>
          <div className="panel-kicker">PRIVATE LOCAL SESSION</div>
          <h2 id="conversation-heading">Conversation</h2>
        </div>
        <div className="connection-state" role="status">
          <span
            aria-hidden="true"
            className={`connection-dot ${apiReady ? "connection-dot-ready" : ""}`}
          />
          {apiReady === null
            ? "Checking local API"
            : !apiReady
              ? "Local API unavailable"
              : inferenceState === "configured_unverified"
                ? "Local inference configured · unverified"
                : "Local API ready · inference not configured"}
        </div>
      </div>

      {apiReady === false && (
        <div className="setup-notice">
          <p>
            A.R.C.H.I.E. cannot reach the local API at {apiBase}. Start the API and check its web
            origin settings, then try again.
          </p>
          <button className="quiet-button" onClick={() => void checkApi()} type="button">
            Check again
          </button>
        </div>
      )}
      {apiReady && inferenceState === "not_configured" && (
        <div className="setup-notice">
          <p>
            The API is responding, but local inference is not configured yet. Prompts will stay here
            until the local model route is enabled.
          </p>
        </div>
      )}

      <div className="capability-status-row">
        <div aria-live="polite" className="activity-status" role="status">
          <span
            aria-hidden="true"
            className={`activity-indicator ${busy ? "activity-indicator-busy" : ""}`}
          />
          <span>
            <small>ASSISTANT ACTIVITY</small>
            <strong>{activity}</strong>
          </span>
        </div>
        <div className="tool-status">
          <span aria-hidden="true" className="tool-status-icon">
            ⌘
          </span>
          <span>
            <small>TOOLS &amp; CONNECTED ACCOUNTS</small>
            <strong>Not enabled in this build</strong>
          </span>
        </div>
      </div>

      <div
        aria-label="Conversation messages"
        aria-live="polite"
        className="message-list"
        role="log"
      >
        {messages.length === 0 && !busy && (
          <div className="conversation-empty">
            <span aria-hidden="true" className="empty-mark">
              ✳
            </span>
            <p>Start with a question, an idea, or something you want to work through.</p>
            <small>
              Your active conversation stays in memory on the local API and ends when you reset it
              or the session expires.
            </small>
          </div>
        )}
        {messages.map((message) => (
          <article className={`message message-${message.role}`} key={message.id}>
            <div className="message-label">{message.role === "user" ? "YOU" : "A.R.C.H.I.E."}</div>
            <p>{message.content}</p>
          </article>
        ))}
        {busy && (
          <div className="message message-assistant" role="status">
            <div className="message-label">A.R.C.H.I.E.</div>
            <p className="thinking-indicator">
              Waiting for a local response<span>…</span>
            </p>
          </div>
        )}
        <div ref={bottomRef} />
      </div>

      {error && (
        <p className="conversation-error" role="alert">
          {error}
        </p>
      )}
      {notice && (
        <p className="conversation-notice" role="status">
          {notice}
        </p>
      )}

      <form className="composer" onSubmit={sendMessage}>
        <label className="visually-hidden" htmlFor="message-draft">
          Your message
        </label>
        <textarea
          id="message-draft"
          maxLength={16_384}
          onChange={(event) => setDraft(event.target.value)}
          onKeyDown={(event) => {
            if (event.key === "Enter" && !event.shiftKey) {
              event.preventDefault();
              event.currentTarget.form?.requestSubmit();
            }
          }}
          placeholder="Write what’s on your mind…"
          rows={2}
          value={draft}
        />
        <div className="composer-footer">
          <span>Offline local route · Shift + Enter for a new line</span>
          <div className="composer-actions">
            <button
              className="quiet-button"
              disabled={busy || (messages.length === 0 && !conversationId)}
              onClick={() => void resetConversation()}
              type="button"
            >
              Reset
            </button>
            <button
              className="send-button"
              disabled={
                busy || !draft.trim() || apiReady !== true || inferenceState === "not_configured"
              }
              type="submit"
            >
              {busy ? "Working…" : "Send"}
              <span aria-hidden="true"> ↗</span>
            </button>
          </div>
        </div>
      </form>
      <p className="conversation-safety-note">
        No hosted fallback is configured. Prompts and responses are not saved in browser storage.
      </p>
    </section>
  );
}
