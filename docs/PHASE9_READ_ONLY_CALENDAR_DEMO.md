# Phase 9 P09-13 read-only calendar workflow

**Task** P09-13 · **Status** Complete as a synthetic read-only preview · **Phase** Personal productivity

## Scope and authorization boundary

This task implements the shape of a read-only calendar workflow using two fixed sample events. It does not connect to Google Calendar or another provider, request OAuth permission, read account data, or create, edit, or delete events. The earlier approved priority order places read-only calendar support after tasks/reminders and daily planning. This task exercises that experience with synthetic data only.

The API endpoint is authenticated with the temporary local session used by the demo pages. It returns fixed event data and marks the response `synthetic_demo` with `changes_applied: false`. This is not proof of provider connection security, personal-content readiness, or online/offline parity.

## Synthetic workflow

The `Calendar demo` page requests `GET /api/v1/calendar/demo/events`. The API returns two fixed sample events, `Sample project check-in` and `Sample weekly review`. Their timestamps are explicit UTC instants in the `Etc/UTC` time zone. The browser formats them in UTC, so the viewer's device zone cannot silently change the meaning of the sample times.

Each event is shown with the source label `A.R.C.H.I.E. synthetic calendar fixture`, its sample event identifier, and its sample revision. The page labels the calendar `A.R.C.H.I.E. sample calendar` and clearly states that the entries are examples, not the owner's appointments. Refresh is a read-only reload. There are no event mutation controls.

## Access and failure behavior

- Requests without a valid temporary local session are rejected.
- The route reads no external host, account, token, calendar, or user-provided event data.
- A failed read displays an unavailable message without claiming the sample was refreshed.
- Event instants include an explicit UTC offset. No local time zone or DST behavior is inferred for these fixed samples.
- Google authorization scopes reviewed in P09-03 remain candidates only. A future provider connection requires an exact API-method and least-privilege review, explicit approval, OAuth/token protection, revocation behavior, and passing personal-content release gates.

## Verification

- API tests cover missing-session rejection and the exact synthetic read-only response.
- The Chrome desktop browser test checks the two event labels, UTC timestamp, source attribution, no-account notice, and absence of event creation/edit controls.
- The full API suite passed 228 tests. Pyright reported zero errors and Ruff passed.
- Web typecheck and ESLint passed with an environment runtime compatibility warning. Focused browser-runner teardown remains a verification limitation.
- The focused Chrome desktop test reported success. The Playwright process did not exit cleanly during teardown, so only the reported test result is recorded.
- No account, model, external service, notification, or personal content was used.

## Open gates

The demo does not provide a real connected calendar, calendar-list selection, provider freshness, pagination, recurring events, attendee or location privacy handling, or multi-calendar conflict analysis. Those need workflow-specific design and permission review before any real source is used. Personal-content use remains NO-GO, and product-wide online/offline parity is not claimed.

## Completion record

P09-13 is complete as a synthetic read-only calendar preview only. A real Google or other calendar integration was not created or authorized by this task. P09-14 has since added an explicit disconnected state and preview-only reconnect guidance. P09-15 permission review and disconnect controls is complete as a provider-neutral preview; P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is complete for synthetic calendar responses; P09-18 external action outcome records is complete as a provider-neutral schema and synthetic validation; P09-C01 and P09-C02 are complete. P09-C03 privacy impact review is complete. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next. Personal-content use remains NO-GO.
