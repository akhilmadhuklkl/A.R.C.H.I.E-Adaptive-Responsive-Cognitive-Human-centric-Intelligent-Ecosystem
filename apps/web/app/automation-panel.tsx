"use client";

export default function AutomationPanel() {
  return (
    <section aria-labelledby="automation-title" className="automation-page">
      <div className="automation-page-heading">
        <div>
          <div className="eyebrow">
            <span className="eyebrow-line" />
            AUTOMATION STATUS
          </div>
          <h1 id="automation-title">
            Intentional <em>actions only.</em>
          </h1>
          <p>Review whether this build has any background schedules or automated actions.</p>
        </div>
      </div>

      <section aria-labelledby="no-automations-title" className="automation-empty-card">
        <div aria-hidden="true" className="automation-empty-icon">
          ◷
        </div>
        <div className="panel-kicker">CURRENT AUTOMATIONS</div>
        <h2 id="no-automations-title">Nothing is scheduled</h2>
        <p>
          This build does not run background tasks or send actions to other services. There are no
          schedules, triggers, pending runs, or automation permissions to manage.
        </p>
        <div aria-label="Automation system status" className="automation-status-line" role="status">
          <span aria-hidden="true" className="automation-status-dot" />
          Automation system not enabled
        </div>
      </section>

      <p className="automation-boundary-note">
        Future scheduled work will need a clear owner-approved purpose, visible timing, a way to
        pause or remove it, and additional confirmation for actions that affect another service.
      </p>
    </section>
  );
}
