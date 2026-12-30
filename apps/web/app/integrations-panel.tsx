"use client";

import { useState } from "react";

export default function IntegrationsPanel() {
  const [showReconnectPreview, setShowReconnectPreview] = useState(false);
  const [showPermissionPreview, setShowPermissionPreview] = useState(false);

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
        <p>This build has no external account connection or provider access token.</p>
        <div className="integration-state-list">
          <div>
            <span>Connection status</span>
            <strong>Not connected</strong>
          </div>
          <div>
            <span>Provider check</span>
            <strong>Unavailable until setup</strong>
          </div>
          <div>
            <span>Reconnect</span>
            <strong>Preview only</strong>
          </div>
        </div>
        <button
          aria-expanded={showReconnectPreview}
          className="task-demo-button"
          onClick={() => setShowReconnectPreview((visible) => !visible)}
          type="button"
        >
          {showReconnectPreview ? "Hide reconnect steps" : "Preview reconnect steps"}
        </button>
        {showReconnectPreview && (
          <section aria-label="Reconnect flow preview" className="integration-reconnect-preview">
            <span className="panel-kicker">NO PROVIDER REQUEST WILL BE SENT</span>
            <h2>When a connected service needs to reconnect</h2>
            <ol>
              <li>
                A.R.C.H.I.E. pauses access when the provider reports expiry, revocation, or missing
                permission.
              </li>
              <li>
                You review the service and the exact read/write permissions before choosing to
                reconnect.
              </li>
              <li>
                The approved flow opens the provider in the system browser. A.R.C.H.I.E. never asks
                for your provider password.
              </li>
              <li>
                The service returns to connected only after the trusted API validates the callback
                and granted permissions.
              </li>
            </ol>
            <p>
              These steps are a preview. No OAuth client, account, token, or reconnect request
              exists in this build.
            </p>
          </section>
        )}
        <div className="integration-permission-card">
          <div className="panel-kicker">PERMISSIONS AND DISCONNECT</div>
          <h2>Review access before connecting</h2>
          <p>
            No service is connected, so this build has no granted permissions to list or revoke.
            Provider-specific permissions can only be shown after a provider and an exact use case
            are approved.
          </p>
          <button
            aria-expanded={showPermissionPreview}
            className="task-demo-button"
            onClick={() => setShowPermissionPreview((visible) => !visible)}
            type="button"
          >
            {showPermissionPreview
              ? "Hide permission guidance"
              : "Review permission and disconnect guidance"}
          </button>
          {showPermissionPreview && (
            <section
              aria-label="Permission and disconnect preview"
              className="integration-reconnect-preview"
            >
              <span className="panel-kicker">NO PERMISSIONS OR PROVIDER ACTIONS ARE AVAILABLE</span>
              <h2>What a future review must show</h2>
              <ul>
                <li>
                  Each requested capability, its purpose, and whether it reads or changes data.
                </li>
                <li>Only the minimum access needed for the approved workflow.</li>
                <li>Whether provider access can be revoked separately from local access.</li>
                <li>What local data is retained or deleted when disconnecting.</li>
              </ul>
              <p>
                No permission is currently granted. Disconnect is unavailable because there is no
                connected service.
              </p>
            </section>
          )}
          <button className="task-demo-button" disabled type="button">
            Disconnect unavailable — no service connected
          </button>
        </div>
      </section>

      <p className="integration-boundary-note">
        A live connection still requires an approved provider and workflow, minimum permissions,
        protected token storage, recovery behavior, and release-gate clearance. This screen does not
        connect an account or authorize an external action.
      </p>
    </section>
  );
}
