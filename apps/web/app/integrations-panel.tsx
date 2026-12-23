"use client";

export default function IntegrationsPanel() {
  return (
    <section aria-labelledby="integrations-title" className="integrations-page">
      <div className="integrations-page-heading">
        <div>
          <div className="eyebrow">
            <span className="eyebrow-line" />
            ACCOUNT CONNECTIONS
          </div>
          <h1 id="integrations-title">
            Your services, <em>your choice.</em>
          </h1>
          <p>See whether A.R.C.H.I.E. can access any external service in this build.</p>
        </div>
      </div>

      <section aria-labelledby="no-integrations-title" className="integration-empty-card">
        <div aria-hidden="true" className="integration-empty-icon">
          ◌
        </div>
        <div className="panel-kicker">CURRENT CONNECTIONS</div>
        <h2 id="no-integrations-title">No services are connected</h2>
        <p>
          This build does not connect to external accounts or request their data. There are no
          connection buttons or permissions to manage here.
        </p>
        <div className="integration-state-list">
          <div>
            <span>External accounts</span>
            <strong>None connected</strong>
          </div>
          <div>
            <span>Data access grants</span>
            <strong>None configured</strong>
          </div>
          <div>
            <span>Offline service data</span>
            <strong>No external cache</strong>
          </div>
        </div>
      </section>

      <p className="integration-boundary-note">
        A service connection can be designed after its exact workflow, minimum permissions, data
        handling, and offline limits are reviewed. Nothing on this screen authorizes an account
        connection or an external action.
      </p>
    </section>
  );
}
