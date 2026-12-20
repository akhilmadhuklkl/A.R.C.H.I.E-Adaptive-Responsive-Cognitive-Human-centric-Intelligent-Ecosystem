# Roadmap

This roadmap is an initial planning outline. Phase contents and dates are provisional until the product scope and technical feasibility are reviewed.

## Required capability delivery sequence

All six capability areas in the PRD are mandatory parts of the overall product scope. This proposed sequence stages their delivery so each can be built and reviewed in useful increments. It assigns no dates and does not remove any required area.

1. **v0.1 Everyday questions and context:** Start with a desktop or web conversation that uses context supplied in the active conversation. Keep persistent memory and external actions out of this first proposal.
2. **v0.2 Software development and GitHub:** Begin with project and repository reading, explanation, and reviewable development assistance.
3. **v0.3 Productivity:** Add selected calendar, task, reminder, and daily overview workflows. Start with read-only actions.
4. **v0.4 Email and messaging:** Add approved search, summarization, and drafting. Require a review and confirmation before sending.
5. **v0.5 Safe automation:** Combine stable, individually approved tool workflows with previews, permissions, and an activity record.
6. **v0.6 Voice and supported devices:** Add voice to the primary client, then extend to selected phone and wearable devices after checking platform limits.

The proposed v0.1 client uses the current Windows development context as a starting assumption. The project owner must confirm the first client and release boundary. Each increment must meet its acceptance checks and privacy and security requirements before the next integration expands access.

1. Product planning — define users, goals, use cases, scope, and success measures.
2. System architecture — compare options and document the selected design and interfaces.
3. Project initialization — establish repository conventions, development setup, and continuous integration.
4. Core backend — implement only the foundation required by the approved first release.
5. Assistant experience — add the first conversational capability and context handling.
6. Tools and orchestration — add approved tools with explicit user controls.
7. Memory — define consent, retention, inspection, and deletion before storing personal memory.
8. Provider integrations — add model providers if needed and document data flow and cost.
9. Productivity integrations — prioritize specific services from user needs.
10. Automation — introduce scheduled or event-driven workflows with safeguards.
11. Voice — assess platform and accessibility requirements.
12. Web or desktop experience — select a primary interface based on the first release.
13. Mobile experience — assess only after the core workflow is validated.
14. Wearable experience — validate platform capability and usefulness before commitment.
15. Production readiness — complete security, privacy, reliability, operations, and release work.

Security, privacy, and quality work should continue throughout development. No timeline is committed.

Phase transition evidence and the distinction between architecture exploration and implementation approval are recorded in `docs/PHASE_GATES.md`.
