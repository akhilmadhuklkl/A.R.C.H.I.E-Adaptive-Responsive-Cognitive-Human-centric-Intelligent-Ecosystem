# Phase 9 P09-16 expired-token behavior preview

**Task** P09-16 · **Status** Complete as a synthetic provider-neutral preview · **Phase** Personal productivity

## Purpose and boundary

There is no approved provider connection or provider token in the current application, so a real expired-token integration test cannot be run. This task records and previews the expected behavior for a definitive expiry response without creating a token, contacting a provider, or pretending that the current connection state changed.

The Integrations page continues to show the actual state as not connected. Its expiry scenario is explicitly labeled synthetic and cannot change that state.

## Expected behavior

| Synthetic condition                                                 | Expected result                                                                                                          |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Trusted provider response definitively reports expiry or revocation | Pause access for the affected service and mark reconnect as required. Do not silently retry or reconnect.                |
| Request times out or provider is unavailable                        | Report status as unknown/unavailable. Do not infer expiry. Keep provider access fail-closed until validity is confirmed. |
| Provider reports a missing required permission                      | Keep the affected capability disabled and present the permission-review path. Do not expand scopes automatically.        |
| User cancels a future reconnect flow                                | Keep access paused and preserve the accurate reconnect-required status. Do not restore the prior connected state.        |

Only an authenticated, validated provider response may establish expiry or revocation. Generic HTTP failures must not be treated as credential expiry. Future provider adapters must map provider-specific responses to these categories deliberately.

## Logging and privacy

The application should record only the minimum redacted outcome needed for support and audit, such as service identifier, normalized failure category, timestamp, and request correlation identifier when available. It must not record access or refresh tokens, authorization codes, full provider response bodies, or personal event/task contents. Secret redaction should happen before an event can reach logs or diagnostics.

## Acceptance and verification

- The screen says no provider token exists and keeps actual connection status as not connected.
- The user can open a synthetic expiry scenario clearly marked as making no provider request.
- The scenario distinguishes definitive expiry from timeout/outage and describes fail-closed access behavior.
- The browser test verifies the scenario is visible, the real status remains not connected, and no Google provider request occurs.
- No real provider, token, account, or personal content is used.

## Completion record

P09-16 is complete as a synthetic provider-neutral expiry behavior preview. No provider token existed to test, and no live expiry test was performed. The page keeps actual status as not connected and explains fail-closed behavior for definitive expiry and unknown status for network failure. P09-17 missing and malformed calendar data is complete for synthetic calendar responses; P09-18 external action outcome records is complete as a provider-neutral schema and synthetic validation; P09-C01 and P09-C02 are complete. P09-C03 privacy impact review is complete. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next. Personal-content use remains NO-GO.
