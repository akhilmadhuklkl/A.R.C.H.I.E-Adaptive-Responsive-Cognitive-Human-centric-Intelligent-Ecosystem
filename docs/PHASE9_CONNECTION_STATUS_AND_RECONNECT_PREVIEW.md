# Phase 9 P09-14 connection status and reconnect preview

**Task** P09-14 · **Status** Complete as a provider-neutral preview · **Phase** Personal productivity

## Purpose and boundary

This task gives the Integrations screen a truthful current connection status and previews what a future reconnect flow must do. The current build has no external account, provider token, OAuth client, or provider connection. The page must say **Not connected** and may not simulate a successful or expired live connection as if it were real.

The reconnect steps are explanatory UI only. Opening them sends no provider request, starts no OAuth transaction, and does not change connection state. P09-15 remains responsible for separately presenting granted permissions and local disconnect controls. This task does not provide a real Connect or Reconnect operation.

## Status model for a future approved connection

The trusted backend must be the authority for status. Browser-local guesses and a previously successful UI state are insufficient.

| Status               | Required meaning                                                                                                    | User-facing behavior                                                                                                                   |
| -------------------- | ------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `not_connected`      | No verified provider credential or connection exists. This is the only real status in the current build.            | State that the account is not connected. Do not offer a live reconnect action.                                                         |
| `connected`          | Provider identity and the exact required granted scopes were verified by the backend, and the credential is usable. | Name the service and verified capabilities. Never infer write permission from a read-only grant.                                       |
| `reconnect_required` | The backend received an expiry, revocation, invalid-credential, or equivalent definitive provider result.           | Pause all access for the service and offer an explicit reconnect action. Do not retry silently.                                        |
| `permission_missing` | The provider did not grant a required scope or it is no longer present.                                             | Keep the affected capability disabled and explain which approved capability is unavailable. Never request broader scope automatically. |
| `unavailable`        | A status check failed or timed out and the backend cannot confirm current validity.                                 | Say status is unknown. Fail closed for provider data access and avoid calling the service connected.                                   |

Only a definitive provider response may transition a verified connection to `reconnect_required` or `permission_missing`. A network failure produces `unavailable`, not an assumed expiry. Mark `connected` only after the trusted callback and granted-scope validation succeed.

## Reconnect sequence preview

1. The trusted backend identifies the service and exact approved operation, then disables provider data access while reconnect is required.
2. The user reviews the service and permissions before choosing to reconnect.
3. The approved OAuth flow opens the provider in the system browser and uses the existing P09-04 state-binding and PKCE requirements.
4. The callback is checked for origin, state, expiry, replay, provider identity, and exact granted scopes.
5. A verified usable credential may transition to `connected`. Cancellation, denial, missing scope, callback error, or timeout leaves access disabled and reports the outcome accurately.

The current screen only shows these steps as a preview. It has no real connection, provider check, credential, OAuth flow, or state transition.

## Acceptance criteria

- Integrations visibly reports that no service is connected in this build.
- The displayed state does not claim a successful provider check or imply a token exists.
- A user can open and close a clearly labeled reconnect-flow preview.
- Preview content distinguishes definitive expiry/revocation from an unknown provider status and requires explicit user initiation for a real reconnect.
- No provider request, OAuth flow, account access, permission request, credential, or personal content is used.
- P09-15 permission review and disconnect controls remain separate work.

## Verification

- A browser test checks the disconnected label, preview-only copy, accessible expanded/collapsed state, and absence of Google provider requests.
- No API route is added because there is no provider status to retrieve and no live connection state to persist.
- The project remains personal-content NO-GO until the protected token store, recovery, provider setup, OAuth validation, permission review, and other release gates are satisfied.

## Completion record

P09-14 is complete as a provider-neutral status and reconnect preview. The Integrations page truthfully shows `Not connected`, and the expandable steps are labeled preview-only with no provider request. Only the `not_connected` state is current in this build. No OAuth flow, account, token, provider check, or personal data was used. P09-15 permission review and disconnect controls is complete as a provider-neutral preview; P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is complete for synthetic calendar responses; P09-18 external action outcome records is complete as a provider-neutral schema and synthetic validation; P09-C01 and P09-C02 are complete. P09-C03 privacy impact review is complete. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next. Personal-content use remains NO-GO.
