# Phase 9 P09-15 permission review and disconnect preview

**Task** P09-15 · **Status** Complete as a provider-neutral preview · **Phase** Personal productivity

## Purpose and boundary

This task explains how permission review and disconnect should work when an approved provider is eventually connected. The current build has no connected service, provider credentials, or granted permissions. The page therefore reports that there is nothing to review or disconnect, and it does not create a fake connection or permission grant.

The preview is informational. It does not request access, revoke provider access, delete local information, or change connection state. P09-16 has since documented expiry behavior as a synthetic preview. Real provider integration remains separately gated.

## Future permission review requirements

- Identify the provider, approved workflow, and each requested capability in plain language.
- Separate read access from write access and explain the user-visible effect of each capability.
- Request the minimum permissions needed for the approved workflow, with no automatic scope expansion.
- Show only permissions confirmed by a trusted provider response. A network error means the permission status is unknown.
- Keep the affected capability disabled if a required permission is missing or cannot be verified.

Exact provider permission names cannot be specified until a provider and workflow have been approved. The preview does not invent permissions or provider scopes.

## Future disconnect requirements

Disconnect must first disable A.R.C.H.I.E.'s use of the provider credential and invalidate local connection state. If provider-side revocation is supported, it should be a distinct, clearly described action with an accurate result. A failed remote revocation must not restore local access or claim that revocation succeeded. The interface must separately explain what local cached data is retained or deleted, and must not erase unrelated local data.

The current page displays a disabled disconnect control because no service is connected. It cannot invoke a local or provider disconnect operation.

## Acceptance criteria

- The page truthfully reports no connected service and no granted permissions.
- Permission guidance distinguishes capability purpose, read/write access, least privilege, unknown status, and provider scope verification.
- Disconnect is visibly unavailable while no connection exists.
- Opening the guidance sends no provider request and causes no permission or connection-state changes.
- The page does not claim provider-side revocation or local-data deletion.
- No account, token, provider, or personal content is used.

## Verification and completion record

The browser test checks that permission guidance is available, no permissions are claimed, the disconnect control is disabled, and no Google provider request occurs. No API changes are made because no real connection state exists to inspect or revoke.

P09-15 is complete as a provider-neutral permission and disconnect preview. The current state remains not connected with no permissions granted. No permission request, provider revocation, disconnect operation, account, token, or personal content was used. P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is complete for synthetic calendar responses; P09-18 external action outcome records is complete as a provider-neutral schema and synthetic validation; P09-C01 and P09-C02 are complete. P09-C03 privacy impact review is complete. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next. Personal-content use remains NO-GO.
