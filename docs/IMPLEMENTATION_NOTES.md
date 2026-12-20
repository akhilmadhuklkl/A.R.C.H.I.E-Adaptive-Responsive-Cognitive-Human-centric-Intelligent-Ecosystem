# v0.1 Implementation Notes and References

## Status and boundary

This is an architecture input document, not a selected design. It preserves the owner-confirmed v0.1 boundary: desktop or web text conversation using active-conversation context, with no app-managed persistent memory, integrations, voice, automation, or external actions.

## Client options to compare

| Option | Useful reference | Questions for A.R.C.H.I.E. |
|---|---|---|
| Browser-based web app, potentially installable as a PWA | [MDN Progressive Web Apps](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps) and [MDN guidance on making PWAs installable](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable) | Does browser access fit the first workflow? Which browsers and versions matter? What storage and service-worker behavior can be avoided or verified for the no-persistent-memory boundary? |
| Native Windows desktop app | [Microsoft Windows app development documentation](https://learn.microsoft.com/windows/apps) | Are native Windows capabilities needed for the first workflow? What deployment, update, accessibility, and maintenance burden would that add? |

Neither option is selected. The owner’s first end-to-end workflow and client preference should guide the comparison.

## Provider and server boundary notes

- Do not place a model-provider secret in browser-delivered code. If a provider API is used, evaluate a server-side boundary or another supported credential-safe design.
- Send only the conversation context required for the current response. Document provider processing, retention, deletion controls, pricing, and account settings before sending real personal content.
- Keep conversation state ephemeral in the application. Verify reset, restart, crash, browser storage, and request logging behavior in the selected implementation.
- Keep operational records content-free by default. Record status, timing, and request identifiers without prompts, responses, or secrets.
- Show provider/network failures as failures and avoid retry behavior that can create duplicate requests without informing the user.

These are constraints to evaluate, not a commitment to a particular backend, provider, hosting service, or authentication scheme.

## Security and quality references

- [OWASP GenAI Security Project, 2025 LLM Top 10](https://genai.owasp.org/llm-top-10/) for LLM application risk guidance. Map selected risks to A.R.C.H.I.E.’s [security review](SECURITY.md) when implementation details are known, and check the project page again when architecture work begins.
- [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) for a reference point when writing the implementation accessibility test plan. The project has not yet selected a formal conformance target.
- [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/) as a possible web application verification checklist if a web architecture is chosen.

## Architecture decision record inputs

Before implementation, record the selected client, supported environment, provider and data boundary, deployment location, authentication need, secret handling, session-state behavior, logging, accessibility target, cost assumptions, and rollback/recovery approach in an architecture decision record. List rejected options and the evidence behind the choice. Keep unresolved owner choices visible in `DECISIONS.md`.

## Reference review

Links were checked during this planning task. Recheck platform and security documentation when the architecture is selected because guidance and product capabilities can change.
