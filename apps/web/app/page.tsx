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
  return (
    <main className="app-frame">
      <a className="skip-link" href="#main-content">
        Skip to content
      </a>

      <aside aria-label="Main navigation" className="side-rail">
        <a aria-label="A.R.C.H.I.E. home" className="brand-lockup" href="#main-content">
          <ArchieMark />
          <span className="brand-copy">
            <strong>A.R.C.H.I.E.</strong>
            <small>PERSONAL ASSISTANT</small>
          </span>
        </a>

        <div className="rail-section-label">WORKSPACE</div>
        <nav className="primary-nav">
          <a aria-current="page" aria-label="Conversation" className="nav-item nav-item-active" href="#main-content">
            <span aria-hidden="true" className="nav-icon">
              ◇
            </span>
            <span>Conversation</span>
            <span aria-hidden="true" className="nav-active-indicator" />
          </a>
          <span aria-disabled="true" className="nav-item nav-item-muted">
            <span aria-hidden="true" className="nav-icon">
              ⚙
            </span>
            <span>Settings & privacy</span>
            <span className="nav-soon">LATER</span>
          </span>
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
            <span className="footer-orbit" aria-hidden="true">◉</span>
            <span>Made for your everyday</span>
          </div>
        </div>
      </aside>

      <section aria-label="A.R.C.H.I.E. workspace" className="workspace">
        <header className="top-bar">
          <div aria-label="Breadcrumb" className="breadcrumb">
            <span>Workspace</span>
            <span aria-hidden="true" className="breadcrumb-separator">/</span>
            <strong>Conversation</strong>
          </div>
          <div className="top-bar-right">
            <span className="route-label">
              <span aria-hidden="true" className="route-pulse" />
              LOCAL ROUTE
            </span>
            <span aria-hidden="true" className="top-bar-divider" />
            <span aria-label="Single user workspace" className="user-avatar">A</span>
          </div>
        </header>

        <div className="main-scroll" id="main-content" tabIndex={-1}>
          <div className="content-wrap">
            <section aria-labelledby="welcome-title" className="welcome-section">
              <div className="welcome-copy">
                <div className="eyebrow">
                  <span className="eyebrow-line" />
                  A SPACE TO THINK CLEARLY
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
                <div className="welcome-actions">
                  <button className="primary-button" disabled type="button">
                    <span aria-hidden="true">＋</span>
                    Conversation is coming next
                  </button>
                  <span className="action-note">The first screen is taking shape</span>
                </div>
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
              <span className="footer-version">WEB WORKSPACE <span>·</span> EARLY BUILD</span>
            </footer>
          </div>
        </div>
      </section>
    </main>
  );
}
