"use client";

import { useState } from "react";
import ConversationPanel from "./conversation-panel";
import AutomationPanel from "./automation-panel";
import IntegrationsPanel from "./integrations-panel";
import SettingsPanel from "./settings-panel";
import TaskDemoPanel from "./task-demo-panel";
import ReminderDemoPanel from "./reminder-demo-panel";
import DailyPlanDemoPanel from "./daily-plan-demo-panel";
import CalendarDemoPanel from "./calendar-demo-panel";

const capabilities = [
  {
    number: "01",
    title: "Think things through",
    detail: "Ask a question, explore an idea, or make sense of what is in front of you.",
    icon: "✳",
  },
  {
    number: "02",
    title: "Find a little order",
    detail: "Bring a short list or schedule and ask for a clear next step.",
    icon: "↗",
  },
  {
    number: "03",
    title: "Shape your words",
    detail: "Work on a draft that stays yours to review and send when you choose.",
    icon: "⌁",
  },
];

function ArchieMark() {
  return (
    <span aria-hidden="true" className="archie-mark">
      <span />
      <span />
      <span />
    </span>
  );
}

export default function Home() {
  const [activePage, setActivePage] = useState<
    | "conversation"
    | "settings"
    | "integrations"
    | "automation"
    | "tasks"
    | "reminders"
    | "plan"
    | "calendar"
  >("conversation");
  const [sessionToken, setSessionToken] = useState<string | null>(null);
  const [conversationGeneration, setConversationGeneration] = useState(0);

  function handleSessionEnded() {
    setSessionToken(null);
    setConversationGeneration((generation) => generation + 1);
  }

  return (
    <main className="app-frame">
      <a className="skip-link" href="#main-content">
        Skip to content
      </a>

      <aside aria-label="Main navigation" className="side-rail">
        <button
          aria-label="A.R.C.H.I.E. home"
          className="brand-lockup"
          onClick={() => setActivePage("conversation")}
          type="button"
        >
          <ArchieMark />
          <span className="brand-copy">
            <strong>A.R.C.H.I.E.</strong>
            <small>PERSONAL ASSISTANT</small>
          </span>
        </button>

        <div className="rail-section-label">WORKSPACE</div>
        <nav aria-label="Primary navigation" className="primary-nav">
          <button
            aria-current={activePage === "conversation" ? "page" : undefined}
            aria-label="Conversation"
            className={`nav-item ${activePage === "conversation" ? "nav-item-active" : ""}`}
            onClick={() => setActivePage("conversation")}
            type="button"
          >
            <span aria-hidden="true" className="nav-icon">
              ◇
            </span>
            <span>Conversation</span>
            <span aria-hidden="true" className="nav-active-indicator" />
          </button>
          <button
            aria-current={activePage === "settings" ? "page" : undefined}
            aria-label="Settings and privacy"
            className={`nav-item ${activePage === "settings" ? "nav-item-active" : ""}`}
            onClick={() => setActivePage("settings")}
            type="button"
          >
            <span aria-hidden="true" className="nav-icon">
              ⚙
            </span>
            <span>Settings &amp; privacy</span>
            {activePage === "settings" && (
              <span aria-hidden="true" className="nav-active-indicator" />
            )}
          </button>
          <button
            aria-current={activePage === "integrations" ? "page" : undefined}
            aria-label="Integrations"
            className={`nav-item ${activePage === "integrations" ? "nav-item-active" : ""}`}
            onClick={() => setActivePage("integrations")}
            type="button"
          >
            <span aria-hidden="true" className="nav-icon">
              ◎
            </span>
            <span>Integrations</span>
            {activePage === "integrations" && (
              <span aria-hidden="true" className="nav-active-indicator" />
            )}
          </button>
          <button
            aria-current={activePage === "automation" ? "page" : undefined}
            aria-label="Automation"
            className={`nav-item ${activePage === "automation" ? "nav-item-active" : ""}`}
            onClick={() => setActivePage("automation")}
            type="button"
          >
            <span aria-hidden="true" className="nav-icon">
              ◷
            </span>
            <span>Automation</span>
            {activePage === "automation" && (
              <span aria-hidden="true" className="nav-active-indicator" />
            )}
          </button>
          <button
            aria-current={activePage === "tasks" ? "page" : undefined}
            aria-label="Synthetic task demo"
            className={`nav-item ${activePage === "tasks" ? "nav-item-active" : ""}`}
            onClick={() => setActivePage("tasks")}
            type="button"
          >
            <span aria-hidden="true" className="nav-icon">
              ✓
            </span>
            <span>Task demo</span>
            {activePage === "tasks" && <span aria-hidden="true" className="nav-active-indicator" />}
          </button>
          <button
            aria-current={activePage === "reminders" ? "page" : undefined}
            aria-label="Synthetic reminder demo"
            className={`nav-item ${activePage === "reminders" ? "nav-item-active" : ""}`}
            onClick={() => setActivePage("reminders")}
            type="button"
          >
            <span aria-hidden="true" className="nav-icon">
              ◷
            </span>
            <span>Reminder demo</span>
            {activePage === "reminders" && (
              <span aria-hidden="true" className="nav-active-indicator" />
            )}
          </button>
          <button
            aria-current={activePage === "plan" ? "page" : undefined}
            aria-label="Synthetic daily plan"
            className={`nav-item ${activePage === "plan" ? "nav-item-active" : ""}`}
            onClick={() => setActivePage("plan")}
            type="button"
          >
            <span aria-hidden="true" className="nav-icon">
              ⇢
            </span>
            <span>Plan demo</span>
            {activePage === "plan" && <span aria-hidden="true" className="nav-active-indicator" />}
          </button>
          <button
            aria-current={activePage === "calendar" ? "page" : undefined}
            aria-label="Synthetic calendar demo"
            className={`nav-item ${activePage === "calendar" ? "nav-item-active" : ""}`}
            onClick={() => setActivePage("calendar")}
            type="button"
          >
            <span aria-hidden="true" className="nav-icon">
              ▦
            </span>
            <span>Calendar demo</span>
            {activePage === "calendar" && (
              <span aria-hidden="true" className="nav-active-indicator" />
            )}
          </button>
          <span aria-disabled="true" className="nav-item nav-item-muted">
            <span aria-hidden="true" className="nav-icon">
              ?
            </span>
            <span>Help</span>
            <span className="nav-soon">LATER</span>
          </span>
        </nav>

        <div className="rail-bottom">
          <div className="local-card">
            <div className="local-card-heading">
              <span aria-hidden="true" className="status-dot" />
              <span>LOCAL DEVELOPMENT</span>
            </div>
            <p>Assistant setup has not been checked in this screen.</p>
            <span className="local-card-foot">No hosted route is selected</span>
          </div>
          <div className="rail-footer">
            <span className="footer-orbit" aria-hidden="true">
              ◉
            </span>
            <span>Made for your everyday</span>
          </div>
        </div>
      </aside>

      <section aria-label="A.R.C.H.I.E. workspace" className="workspace">
        <header className="top-bar">
          <div aria-label="Breadcrumb" className="breadcrumb">
            <span>Workspace</span>
            <span aria-hidden="true" className="breadcrumb-separator">
              /
            </span>
            <strong>
              {activePage === "settings"
                ? "Settings & privacy"
                : activePage === "integrations"
                  ? "Integrations"
                  : activePage === "automation"
                    ? "Automation"
                    : activePage === "tasks"
                      ? "Task demo"
                      : activePage === "reminders"
                        ? "Reminder demo"
                        : activePage === "plan"
                          ? "Daily plan"
                          : "Conversation"}
            </strong>
          </div>
          <div className="top-bar-right">
            <span className="route-label">
              <span aria-hidden="true" className="route-pulse" />
              LOCAL ROUTE
            </span>
            <span aria-hidden="true" className="top-bar-divider" />
            <span aria-label="Single user workspace" className="user-avatar">
              A
            </span>
          </div>
        </header>

        <div className="main-scroll" id="main-content" tabIndex={-1}>
          <div className="content-wrap">
            <section aria-label="Conversation workspace" hidden={activePage !== "conversation"}>
              <section aria-labelledby="welcome-title" className="welcome-section">
                <div className="welcome-copy">
                  <div className="eyebrow">
                    <span className="eyebrow-line" />A SPACE TO THINK CLEARLY
                  </div>
                  <h1 id="welcome-title">
                    A little more room
                    <br />
                    <em>to think.</em>
                  </h1>
                  <p className="welcome-description">
                    Questions, plans, half-formed ideas. Start with what is on your mind and work it
                    through at your own pace.
                  </p>
                </div>

                <div aria-hidden="true" className="orbital-art">
                  <div className="orbital-halo orbital-halo-outer" />
                  <div className="orbital-halo orbital-halo-inner" />
                  <div className="orbital-core">
                    <ArchieMark />
                  </div>
                  <span className="orbit-point orbit-point-one" />
                  <span className="orbit-point orbit-point-two" />
                  <span className="orbit-point orbit-point-three" />
                  <span className="orbit-caption orbit-caption-top">AWARENESS</span>
                  <span className="orbit-caption orbit-caption-bottom">IN YOUR CONTROL</span>
                </div>
              </section>

              <ConversationPanel
                key={conversationGeneration}
                onSessionToken={setSessionToken}
                sessionToken={sessionToken}
              />

              <section aria-labelledby="capabilities-title" className="capabilities-section">
                <div className="section-heading">
                  <div>
                    <div className="section-kicker">A.R.C.H.I.E. CAN GROW WITH YOU</div>
                    <h2 id="capabilities-title">Start with the everyday</h2>
                  </div>
                  <span className="section-index">01 — 03</span>
                </div>

                <div className="capability-grid">
                  {capabilities.map((capability) => (
                    <article className="capability-card" key={capability.number}>
                      <div className="capability-card-top">
                        <span className="capability-number">{capability.number}</span>
                        <span aria-hidden="true" className="capability-icon">
                          {capability.icon}
                        </span>
                      </div>
                      <h3>{capability.title}</h3>
                      <p>{capability.detail}</p>
                    </article>
                  ))}
                </div>
              </section>

              <footer className="content-footer">
                <span>Local first, with you in control.</span>
                <span className="footer-version">
                  WEB WORKSPACE <span>·</span> EARLY BUILD
                </span>
              </footer>
            </section>
            <section aria-label="Settings and privacy" hidden={activePage !== "settings"}>
              <SettingsPanel
                onBack={() => setActivePage("conversation")}
                onSessionEnded={handleSessionEnded}
                sessionToken={sessionToken}
              />
              <footer className="content-footer">
                <span>Local first, with you in control.</span>
                <span className="footer-version">
                  WEB WORKSPACE <span>·</span> EARLY BUILD
                </span>
              </footer>
            </section>
            <section aria-label="Integrations" hidden={activePage !== "integrations"}>
              <IntegrationsPanel />
              <footer className="content-footer">
                <span>Local first, with you in control.</span>
                <span className="footer-version">
                  WEB WORKSPACE <span>·</span> EARLY BUILD
                </span>
              </footer>
            </section>
            <section aria-label="Automation" hidden={activePage !== "automation"}>
              <AutomationPanel />
              <footer className="content-footer">
                <span>Local first, with you in control.</span>
                <span className="footer-version">
                  WEB WORKSPACE <span>·</span> EARLY BUILD
                </span>
              </footer>
            </section>
            {activePage === "tasks" && (
              <section aria-label="Synthetic task demo">
                <TaskDemoPanel onSessionToken={setSessionToken} sessionToken={sessionToken} />
                <footer className="content-footer">
                  <span>Local first, with you in control.</span>
                  <span className="footer-version">
                    WEB WORKSPACE <span>·</span> EARLY BUILD
                  </span>
                </footer>
              </section>
            )}
            {activePage === "reminders" && (
              <section aria-label="Synthetic reminder demo">
                <ReminderDemoPanel onSessionToken={setSessionToken} sessionToken={sessionToken} />
                <footer className="content-footer">
                  <span>Local first, with you in control.</span>
                  <span className="footer-version">
                    WEB WORKSPACE <span>·</span> EARLY BUILD
                  </span>
                </footer>
              </section>
            )}
            {activePage === "plan" && (
              <section aria-label="Synthetic daily plan">
                <DailyPlanDemoPanel onSessionToken={setSessionToken} sessionToken={sessionToken} />
                <footer className="content-footer">
                  <span>Local first, with you in control.</span>
                  <span className="footer-version">
                    WEB WORKSPACE <span>·</span> EARLY BUILD
                  </span>
                </footer>
              </section>
            )}
            {activePage === "calendar" && (
              <section aria-label="Synthetic read-only calendar">
                <CalendarDemoPanel onSessionToken={setSessionToken} sessionToken={sessionToken} />
                <footer className="content-footer">
                  <span>Local first, with you in control.</span>
                  <span className="footer-version">
                    WEB WORKSPACE <span>·</span> EARLY BUILD
                  </span>
                </footer>
              </section>
            )}
          </div>
        </div>
      </section>
    </main>
  );
}
