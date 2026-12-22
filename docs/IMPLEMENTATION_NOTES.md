# Implementation Notes and References

## Status and scope

This document translates confirmed product and architecture decisions into implementation guidance for the first browser-based web client. It does not make a new provider, hosting, authentication, database, or model decision.

The initial product boundary is a text conversation using the active conversation context. The application has no persistent personal memory, service integrations, voice, external action tools, or agent orchestration in this scope. All six capability areas remain required in the overall product, and the owner requires online and offline operation. Full functionality parity has not yet been designed or demonstrated.

## Confirmed implementation baseline

- Build the first client as a browser-based web app with a distinctive, project-owned interface. Streamlit is excluded, and a native Windows client is not required for the initial release.
- Use Next.js App Router with React and TypeScript for the web client, and FastAPI with Python for the separate API boundary. Version pins and developer tooling are documented in [`STACK_DECISION.md`](STACK_DECISION.md) and [`DEPENDENCY_MANAGEMENT.md`](DEPENDENCY_MANAGEMENT.md).
- Keep the browser responsible for presentation, accessible interaction, and active-session UI. Keep trusted request validation, route enforcement, provider credentials, and future tool authorization inside the API or another explicitly reviewed trusted boundary.
- The API contract and normalized failures should follow [`API_CONVENTIONS.md`](API_CONVENTIONS.md). Do not add a second Next.js inference/API path that bypasses the FastAPI route, session, or approval policy.

## Client and rendering guidance

Next.js App Router layouts and pages are Server Components by default. Use Client Components only where interaction, browser APIs, or client state require them. Treat the server/client boundary as a security and data-flow boundary. Never import provider credentials or trusted policy into browser-delivered modules. Verify that generated client assets contain no secrets.

The selected first client is a browser app. PWA installability is optional future enhancement and remains undecided. A manifest or install prompt does not provide offline inference or prove feature parity.

## Offline, cache, and local-service guidance

- Separate offline UI availability from offline assistant capability. Cached HTML, JavaScript, CSS, icons, and other allow-listed static assets can make interface resources available offline, but model inference and each product capability need their own local design and tests.
- If a service worker is later introduced, allow-list static assets and version caches deliberately. Do not cache prompts, responses, provider credentials, session identifiers, or authenticated API responses. Test cache contents, update behavior, eviction, reset, and restart handling.
- Browser storage APIs are persistence surfaces even when used for convenience. Do not put conversation content in local storage, IndexedDB, Cache Storage, or service-worker queues unless a later reviewed design explicitly authorizes and specifies retention and deletion.
- Before exposing local inference through a loopback API, select and test host/origin validation, restrictive CORS, request authentication or equivalent protection, safe interface binding, and malicious-origin behavior. Loopback is not a security boundary by itself.
- Do not silently switch from local to hosted inference when the local route fails. Preserve the explicit route choice described in [`REQUEST_ROUTING.md`](REQUEST_ROUTING.md).

## API, session, and failure guidance

- Keep active context bounded to one authorized session and clear app-managed context on reset/end. Do not add a database or persistent conversation memory to the initial scope.
- Use request identifiers and operational status/timing metadata where useful. Do not include prompt, response, credentials, or unnecessary personal data in logs, traces, error pages, or analytics.
- Report timeouts, unavailable routes, cancellation, and partial streams as incomplete/failure states. Keep retries on the original route unless the owner explicitly chooses a different route.
- Follow [`CONVERSATION_CONTEXT.md`](CONVERSATION_CONTEXT.md), [`MEMORY_BOUNDARIES.md`](MEMORY_BOUNDARIES.md), [`FAILURE_RECOVERY.md`](FAILURE_RECOVERY.md), and [`CONFIGURATION_SECRETS.md`](CONFIGURATION_SECRETS.md) when implementing these boundaries.

## Accessibility and security references

- Use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) as the current W3C accessibility reference for the interface and test plan. The project has not selected a formal conformance target. Verify keyboard operation, visible focus, semantics, zoom/reflow, contrast, error/status announcements, and reduced-motion behavior in the implemented flows.
- Review the [OWASP GenAI LLM Top 10 for 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) when adding model-backed behavior, and map applicable risks to [`PHASE2_SECURITY_REVIEW.md`](PHASE2_SECURITY_REVIEW.md) and the implementation threat review. This reference does not itself establish security.
- Use [OWASP ASVS 5.0](https://asvs.owasp.org/) as a candidate web/API verification checklist when source and deployment architecture exist. Select applicable requirements instead of claiming blanket compliance.
- Consult the [Next.js App Router documentation](https://nextjs.org/docs/app), especially [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components), and the [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) for framework conventions. Recheck framework guidance against the pinned project version at implementation time.
- For future PWA work, consult MDN on [installability](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable), [offline operation](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Offline_and_background_operation), and [caching](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Caching). Browser and platform support varies, and caching must be reviewed against the no-persistent-conversation boundary.

## Decisions still required before affected work

| Decision                                                                                               | Needed before                                                   |
| ------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------- |
| Representative conversation workflow and supported browser/OS matrix                                   | Final interface behavior and compatibility/release acceptance   |
| Local inference runtime/model, hardware suitability, model license, and offline capability per feature | Local inference implementation or any full offline-parity claim |
| Hosted provider, data handling, retention, and cost                                                    | Sending real personal context to a hosted route                 |
| Authentication and deployment topology                                                                 | Any remote or public application deployment                     |
| Formal accessibility conformance target and specific owner needs                                       | Final accessibility acceptance plan                             |
| Service workflows, account scope, and read/write permissions                                           | Each concrete third-party integration                           |
| Agent roles, delegation, confirmation, and action limits                                               | Agent orchestration or consequential tools                      |

No monthly spending limit is set for now. This is not authorization for paid providers or infrastructure. Keep paid usage disabled until the owner reviews a concrete cost and data-handling proposal.

## Reference review

Official framework, browser-platform, accessibility, and security references above were checked on 2026-12-22. Recheck versioned framework and security guidance when the corresponding implementation work starts. The links provide design input, not proof of compatibility or compliance.
