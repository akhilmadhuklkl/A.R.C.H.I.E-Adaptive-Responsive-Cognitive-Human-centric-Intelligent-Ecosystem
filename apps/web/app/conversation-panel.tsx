"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import type { FormEvent } from "react";

type ChatMessage = { id: string; role: "user" | "assistant"; content: string };
type ActiveConversation = {
  id: string;
  apiId: string | null;
  contextExpired: boolean;
  recoveryRequired: boolean;
  title: string;
  messages: ChatMessage[];
};
type SessionResult = { bearer_token: string };
type ConversationResult = { conversation_id: string };
type TurnResult = {
  content: string;
  model: string;
  context_truncated: boolean;
  metadata: { requested_route_mode: string } | null;
};
type ApiStatus = { readiness?: { status?: string; checks?: { inference?: string } } };
type SafeErrorReport = {
  operation: string;
  code: string;
  status: number | null;
  requestId: string | null;
};

class LocalApiError extends Error {
  readonly report: SafeErrorReport;

  constructor(message: string, report: SafeErrorReport) {
    super(message);
    this.name = "LocalApiError";
    this.report = report;
  }
}

const apiBase = (
  process.env.NEXT_PUBLIC_ARCHIE_API_BASE_URL ?? "http://127.0.0.1:8000/api/v1"
).replace(/\/$/, "");

async function readError(response: Response, operation: string): Promise<LocalApiError> {
  let message = "The local API could not complete the request.";
  let code = "request_failed";
  let requestId = response.headers.get("X-Request-ID");
  try {
    const body = (await response.json()) as {
      error?: { code?: string; message?: string; request_id?: string };
    };
    if (body.error?.message) message = body.error.message;
    if (body.error?.code && /^[A-Za-z0-9_-]{1,64}$/.test(body.error.code)) code = body.error.code;
    if (body.error?.request_id) requestId = body.error.request_id;
  } catch {
    // Keep only fixed, content-free diagnostics when the response is not the expected envelope.
  }
  if (!requestId || !/^[A-Za-z0-9._:-]{1,128}$/.test(requestId)) requestId = null;
  return new LocalApiError(message, { operation, code, status: response.status, requestId });
}

export default function ConversationPanel({
  sessionToken,
  onSessionToken,
}: {
  sessionToken: string | null;
  onSessionToken: (token: string | null) => void;
}) {
  const [apiReady, setApiReady] = useState<boolean | null>(null);
  const [inferenceState, setInferenceState] = useState<string | null>(null);
  const [conversations, setConversations] = useState<ActiveConversation[]>([
    {
      id: "initial",
      apiId: null,
      contextExpired: false,
      recoveryRequired: false,
      title: "New conversation",
      messages: [],
    },
  ]);
  const [activeConversationId, setActiveConversationId] = useState("initial");
  const [draft, setDraft] = useState("");
  const [busy, setBusy] = useState(false);
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");
  const [safeErrorReport, setSafeErrorReport] = useState<SafeErrorReport | null>(null);
  const bottomRef = useRef<HTMLDivElement>(null);
  const abortControllerRef = useRef<AbortController | null>(null);
  const activeConversation =
    conversations.find((conversation) => conversation.id === activeConversationId) ??
    conversations[0];
  const messages = activeConversation.messages;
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

  useEffect(() => () => abortControllerRef.current?.abort(), []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ block: "end", behavior: "smooth" });
  }, [messages, busy]);

  async function getSession(signal: AbortSignal): Promise<string> {
    if (sessionToken) return sessionToken;
    const response = await fetch(`${apiBase}/sessions`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: "{}",
      signal,
    });
    if (!response.ok) throw await readError(response, "Create local session");
    const created = (await response.json()) as SessionResult;
    onSessionToken(created.bearer_token);
    return created.bearer_token;
  }

  async function getConversation(
    token: string,
    localId: string,
    signal: AbortSignal,
  ): Promise<string> {
    const current = conversations.find((conversation) => conversation.id === localId);
    if (current?.apiId) return current.apiId;
    const response = await fetch(`${apiBase}/conversations`, {
      method: "POST",
      headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
      body: "{}",
      signal,
    });
    if (!response.ok) throw await readError(response, "Start conversation");
    const created = (await response.json()) as ConversationResult;
    setConversations((items) =>
      items.map((item) =>
        item.id === localId ? { ...item, apiId: created.conversation_id } : item,
      ),
    );
    return created.conversation_id;
  }

  async function sendMessage(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const prompt = draft.trim();
    if (!prompt || busy || activeConversation.contextExpired || activeConversation.recoveryRequired)
      return;
    setDraft("");
    setError("");
    setSafeErrorReport(null);
    setNotice("");
    const controller = new AbortController();
    abortControllerRef.current = controller;
    const localId = activeConversation.id;
    const userMessageId = crypto.randomUUID();
    setConversations((items) =>
      items.map((item) =>
        item.id === localId
          ? {
              ...item,
              title:
                item.messages.length === 0 ? prompt.replace(/\s+/g, " ").slice(0, 48) : item.title,
              messages: [...item.messages, { id: userMessageId, role: "user", content: prompt }],
            }
          : item,
      ),
    );
    setBusy(true);
    try {
      const token = await getSession(controller.signal);
      const conversation = await getConversation(token, localId, controller.signal);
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
          signal: controller.signal,
        },
      );
      if (!response.ok) throw await readError(response, "Generate response");
      const result = (await response.json()) as TurnResult;
      setConversations((items) =>
        items.map((item) =>
          item.id === localId
            ? {
                ...item,
                messages: [
                  ...item.messages,
                  { id: crypto.randomUUID(), role: "assistant", content: result.content },
                ],
              }
            : item,
        ),
      );
      setNotice(
        `${result.model} · local route${result.context_truncated ? " · earlier context was shortened" : ""}`,
      );
    } catch (cause) {
      if (cause instanceof Error && cause.name === "AbortError") {
        const message =
          "Response cancelled. The outcome is unknown, so this conversation is locked. Reset it or start a new conversation before retrying. The local model may continue after disconnect.";
        setError(message);
        setSafeErrorReport({
          operation: "Generate response",
          code: "request_cancelled",
          status: null,
          requestId: null,
        });
        setDraft(prompt);
        setConversations((items) =>
          items.map((item) =>
            item.id === localId
              ? {
                  ...item,
                  recoveryRequired: true,
                  messages: item.messages.filter((message) => message.id !== userMessageId),
                }
              : item,
          ),
        );
        return;
      }
      const message =
        cause instanceof LocalApiError
          ? cause.message
          : "The local API request could not be completed. Check the local service and browser origin settings.";
      setError(message);
      setSafeErrorReport(
        cause instanceof LocalApiError
          ? cause.report
          : {
              operation: "Local API request",
              code: "network_unavailable",
              status: null,
              requestId: null,
            },
      );
      if (message.toLowerCase().includes("session") || message.includes("401")) {
        onSessionToken(null);
        setConversations((items) =>
          items.map((item) => ({ ...item, apiId: null, contextExpired: true })),
        );
      }
    } finally {
      if (abortControllerRef.current === controller) abortControllerRef.current = null;
      setBusy(false);
    }
  }

  async function resetConversation() {
    setError("");
    setNotice("");
    setSafeErrorReport(null);
    if (sessionToken && activeConversation.apiId) {
      try {
        const response = await fetch(
          `${apiBase}/conversations/${encodeURIComponent(activeConversation.apiId)}`,
          {
            method: "DELETE",
            headers: { Authorization: `Bearer ${sessionToken}` },
          },
        );
        if (!response.ok && response.status !== 404) {
          throw await readError(response, "Reset conversation");
        }
      } catch (cause) {
        const message =
          cause instanceof LocalApiError
            ? cause.message
            : "The local API request could not be completed. Check the local service and browser origin settings.";
        setError(message);
        setSafeErrorReport(
          cause instanceof LocalApiError
            ? cause.report
            : {
                operation: "Reset conversation",
                code: "network_unavailable",
                status: null,
                requestId: null,
              },
        );
        if (message.toLowerCase().includes("session") || message.includes("401")) {
          onSessionToken(null);
          setConversations((items) =>
            items.map((item) => ({ ...item, apiId: null, contextExpired: true })),
          );
        }
        return;
      }
    }
    setConversations((items) =>
      items.map((item) =>
        item.id === activeConversation.id
          ? {
              ...item,
              apiId: null,
              contextExpired: false,
              recoveryRequired: false,
              title: "New conversation",
              messages: [],
            }
          : item,
      ),
    );
    setNotice("This conversation was reset.");
  }

  function startConversation() {
    if (busy) return;
    const next = {
      id: crypto.randomUUID(),
      apiId: null,
      contextExpired: false,
      recoveryRequired: false,
      title: "New conversation",
      messages: [],
    };
    setConversations((items) => [...items, next]);
    setActiveConversationId(next.id);
    setError("");
    setNotice("");
    setDraft(activeConversation.recoveryRequired ? draft : "");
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
      {activeConversation.contextExpired && (
        <div className="setup-notice" role="alert">
          <p>
            The local session expired. Start a new conversation to continue. Earlier server context
            is no longer available.
          </p>
        </div>
      )}
      {activeConversation.recoveryRequired && (
        <div className="setup-notice" role="alert">
          <p>
            The cancelled response has an unknown outcome. This conversation cannot safely continue
            until it is reset. Start a new conversation before retrying the prompt.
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

      <nav aria-label="Conversations in this browser session" className="conversation-history">
        <button
          className="new-conversation-button"
          disabled={busy}
          onClick={startConversation}
          type="button"
        >
          <span aria-hidden="true">＋</span> New
        </button>
        <div className="conversation-history-list">
          {conversations.map((conversation, index) => (
            <button
              aria-current={conversation.id === activeConversation.id ? "page" : undefined}
              className={`history-item ${conversation.id === activeConversation.id ? "history-item-active" : ""}`}
              disabled={busy}
              key={conversation.id}
              onClick={() => {
                setActiveConversationId(conversation.id);
                setError("");
                setNotice("");
                setDraft("");
              }}
              title={conversation.title}
              type="button"
            >
              <span className="history-index">{String(index + 1).padStart(2, "0")}</span>
              <span className="history-title">{conversation.title}</span>
            </button>
          ))}
        </div>
      </nav>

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
      {error && safeErrorReport && (
        <details className="safe-error-details">
          <summary>Safe diagnostic details</summary>
          <dl>
            <div>
              <dt>Operation</dt>
              <dd>{safeErrorReport.operation}</dd>
            </div>
            <div>
              <dt>Error code</dt>
              <dd>{safeErrorReport.code}</dd>
            </div>
            <div>
              <dt>HTTP status</dt>
              <dd>{safeErrorReport.status ?? "Unavailable"}</dd>
            </div>
            {safeErrorReport.requestId && (
              <div>
                <dt>Request ID</dt>
                <dd>{safeErrorReport.requestId}</dd>
              </div>
            )}
          </dl>
          <p>No prompt, response, bearer token, or raw server content is included.</p>
        </details>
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
            {busy && (
              <button
                className="quiet-button"
                onClick={() => abortControllerRef.current?.abort()}
                type="button"
              >
                Cancel response
              </button>
            )}
            <button
              className="quiet-button"
              disabled={busy || (messages.length === 0 && !activeConversation.apiId)}
              onClick={() => void resetConversation()}
              type="button"
            >
              Reset
            </button>
            <button
              className="send-button"
              disabled={
                busy ||
                activeConversation.contextExpired ||
                activeConversation.recoveryRequired ||
                !draft.trim() ||
                apiReady !== true ||
                inferenceState === "not_configured"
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
