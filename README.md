# A.R.C.H.I.E

**Adaptive Responsive Cognitive Human-centric Intelligent Ecosystem**

A.R.C.H.I.E. is a personal AI assistant project inspired by J.A.R.V.I.S. and F.R.I.D.A.Y. The long-term product scope includes everyday assistance, productivity, voice across supported devices, safe automation, email and messaging help, and software development workflows.

## Project status

🚧 **Development in progress. A.R.C.H.I.E. is not ready for personal use.** Phase 6 design and governance work is complete. Phase 7’s 26 planned memory design/governance tasks and the exit-gate reconciliation are complete, and the owner confirmed the design/governance exit. The current v0.1 application does not implement persistent personal memory, connected account integrations, or external actions. Phase 7 used synthetic examples only. Real personal-content use remains NO-GO pending adequate protection, recovery, and online/offline validation. Product-wide online/offline parity is not claimed. All 26 planned Phase 8 AI provider tasks are complete as design, implementation, evaluation, and governance work. Phase 8 is complete. Phase 9 planned work is complete. P09-01 through P09-18 and P09-C01 through P09-C08 are complete within their documented design, synthetic, review, and evidence boundaries. All 30 Chrome desktop and mobile browser tests pass through the isolated E2E runner. Bundled Chromium projects await their browser install. Release gates remain open. Phase 10 is in progress with P10-C01 and P10-01 through P10-14 complete within documented boundaries, and P10-15 is next. P10-06 provides the synthetic inventory, P10-07 demonstrates temporary pause/resume controls, P10-08 previews dry runs, P10-09 demonstrates a synthetic approval gate, and P10-10 displays proposed execution and retry limits without enforcing them, and P10-11 previews in-memory duplicate-key suppression without protecting real actions, and P10-12 previews missed-run and daylight-saving cases using fixed examples, and P10-13 previews content-minimizing notices for failed and unknown outcomes without delivering them, and P10-14 shows that instruction-like event text is untrusted data with no tool authority. Twelve unit tests cover inventory, approval, execution-limit, duplicate-key, schedule, failure-notice, and injection-boundary fixtures, and the current Chrome desktop and mobile suite passes 48 tests. Expired-token and revocation handling now clear associated session state when the event is detected. A periodic expiry sweep remains unverified and must be resolved before personal data is stored. P09-07 is a fixed-fixture task workflow preview only. P09-08 is a fixed-choice reminder preview with explicit confirmation and no notification delivery. P09-09 is a read-only daily plan from fixed sample data. P09-10 records time-zone and recurrence design rules only. P09-11 records duplicate and conflict handling rules only. P09-12 labels synthetic task and reminder sources in the daily-plan preview only. P09-13 is a synthetic read-only calendar preview with no provider connection. P09-14 shows the disconnected state and preview-only reconnect steps. Product release remains blocked by unresolved runtime, recovery, security, offline, and personal-content gates. No hosted provider or account has been selected or connected, and no paid use is authorized. A local inference route is available only for development and evaluation. See the [project tracker](outputs/archie_project_tracker/ARCHIE_Project_Tracker.xlsx), [progress notes](docs/PROGRESS.md), [Phase 9 security review](docs/PHASE9_SECURITY_THREAT_REVIEW.md), [Phase 9 acceptance criteria](docs/PHASE9_ACCEPTANCE_CRITERIA.md), [Phase 9 implementation notes](docs/PHASE9_IMPLEMENTATION_NOTES_AND_REFERENCES.md), [Phase 9 failure and recovery review](docs/PHASE9_FAILURE_AND_RECOVERY_REVIEW.md), and [Phase 9 completion evidence and lessons](docs/PHASE9_COMPLETION_EVIDENCE_AND_LESSONS.md) for current limits, outcomes, and follow-ups, and the [Phase 10 scope and dependency review](docs/PHASE10_SCOPE_AND_DEPENDENCY_REVIEW.md) for the current automation sequence, and the [Phase 10 automation categories](docs/PHASE10_AUTOMATION_CATEGORIES.md) for the proposed category and control model, and the [Phase 10 trigger, condition, and action model](docs/PHASE10_TRIGGER_CONDITION_ACTION_MODEL.md) for workflow evaluation boundaries, and the [Phase 10 scheduled workflow schema](docs/PHASE10_SCHEDULED_WORKFLOW_SCHEMA.md) for schedule and recurrence design, and the [Phase 10 event-driven workflow schema](docs/PHASE10_EVENT_DRIVEN_WORKFLOW_SCHEMA.md) for event-source and validation boundaries, and the [Phase 10 execution history and audit events](docs/PHASE10_EXECUTION_HISTORY_AND_AUDIT_EVENTS.md) for content-minimizing records, and the [Phase 10 automation inventory preview](docs/PHASE10_AUTOMATION_INVENTORY_PREVIEW.md) for the user-visible synthetic inventory, and the [Phase 10 pause/resume control preview](docs/PHASE10_PAUSE_RESUME_CONTROL_PREVIEW.md) for the temporary controls and their limits, and the [Phase 10 dry-run preview](docs/PHASE10_DRY_RUN_PREVIEW.md) for sample-only trigger and condition previews, and the [Phase 10 consequential-action approval preview](docs/PHASE10_CONSEQUENTIAL_APPROVAL_PREVIEW.md) for simulated approval and denial boundaries, and the [Phase 10 execution and retry limits preview](docs/PHASE10_EXECUTION_RETRY_LIMITS_PREVIEW.md) for proposed, non-enforced runtime limits, and the [Phase 10 duplicate action prevention preview](docs/PHASE10_DUPLICATE_ACTION_PREVENTION_PREVIEW.md) for the synthetic duplicate-key boundary. and the [Phase 10 schedule and time-zone edge-case preview](docs/PHASE10_SCHEDULE_TIMEZONE_EDGE_CASES_PREVIEW.md) for fixed missed-run and daylight-saving examples. and the [Phase 10 failure notification preview](docs/PHASE10_FAILURE_NOTIFICATION_PREVIEW.md) for the synthetic failure and unknown-outcome notice boundaries. and the [Phase 10 prompt-injection event-data preview](docs/PHASE10_PROMPT_INJECTION_EVENT_DATA_PREVIEW.md) for the synthetic untrusted-input boundary.

## Repository metadata

- **Project name:** A.R.C.H.I.E.
- **Expanded name:** Adaptive Responsive Cognitive Human-centric Intelligent Ecosystem
- **Repository:** [`akhilmadhuklkl/A.R.C.H.I.E-Adaptive-Responsive-Cognitive-Human-centric-Intelligent-Ecosystem`](https://github.com/akhilmadhuklkl/A.R.C.H.I.E-Adaptive-Responsive-Cognitive-Human-centric-Intelligent-Ecosystem)
- **Visibility:** Public
- **Default branch:** `main`
- **License:** MIT. See [`LICENSE`](LICENSE) for the terms.

## Guiding principles

- Keep the user in control of consequential actions.
- Protect personal data and use the minimum access needed.
- Make capabilities, data handling, and limitations clear.
- Build in small, reviewable phases.
- Design for accessibility, reliability, and maintainability.
- Do not claim an online/offline capability until it is tested in both modes.

## Planned capabilities

All six areas are required parts of the overall product scope. They will be delivered in phases. The current v0.1 planning boundary is text conversation using active-conversation context, without persistent personal memory, external integrations, or external actions. Later capabilities require their own workflow, permission, privacy, security, and recovery reviews.

## Documentation

- [Product requirements](docs/PRD.md)
- [Software requirements](docs/SRS.md)
- [Roadmap](docs/ROADMAP.md)
- [Use cases](docs/USE_CASES.md)
- [Current tools and integration map](docs/INTEGRATIONS.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Implementation notes](docs/IMPLEMENTATION_NOTES.md)
- [Security and privacy](docs/SECURITY.md)
- [Memory limitations and planned owner controls](docs/PHASE7_MEMORY_LIMITATIONS_AND_CONTROLS.md)
- [Phase 7 exit-gate reconciliation](docs/PHASE7_EXIT_GATE_RECONCILIATION.md)
- [Decisions](docs/DECISIONS.md)
- [Tasks and progress](docs/PROGRESS.md)
- [Phase 4 checkpoint evidence](docs/PHASE4_COMPLETION_EVIDENCE.md)
- [Provider selection and routing policy](docs/REQUEST_ROUTING.md)
- [Local inference evaluation](docs/LOCAL_INFERENCE_EVALUATION.md)
- [Repository structure](docs/REPOSITORY_STRUCTURE.md)
- [Contributing](CONTRIBUTING.md)
- [Coding agent instructions](AGENTS.md)
- [Branch and commit conventions](docs/BRANCH_AND_COMMIT_CONVENTIONS.md)
- [Environment configuration examples](docs/ENVIRONMENT_CONFIGURATION.md)
- [Phase 8 provider configuration validation](docs/PHASE8_PROVIDER_CONFIGURATION_VALIDATION.md)
- [Phase 8 model capability metadata](docs/PHASE8_MODEL_CAPABILITY_METADATA.md)
- [Phase 8 timeout and retry policy](docs/PHASE8_TIMEOUT_AND_RETRY_POLICY.md)
- [Phase 8 rate-limit and quota policy](docs/PHASE8_RATE_LIMIT_AND_QUOTA_POLICY.md)
- [Phase 8 provider health checks](docs/PHASE8_PROVIDER_HEALTH_CHECKS.md)
- [Phase 8 provider usage and cost records](docs/PHASE8_PROVIDER_USAGE_AND_COST_RECORDS.md)
- [Phase 8 model fallback rules](docs/PHASE8_MODEL_FALLBACK_RULES.md)
- [Phase 8 structured output validation](docs/PHASE8_STRUCTURED_OUTPUT_VALIDATION.md)
- [Phase 8 tool-call compatibility](docs/PHASE8_TOOL_CALL_COMPATIBILITY.md)
- [Phase 8 provider secret handling](docs/PHASE8_PROVIDER_SECRET_HANDLING.md)
- [Phase 8 provider quality evaluation](docs/PHASE8_PROVIDER_QUALITY_EVALUATION.md)
- [Phase 8 latency and operating-cost review](docs/PHASE8_LATENCY_AND_OPERATING_COST.md)
- [Phase 8 supported provider versions](docs/PHASE8_SUPPORTED_PROVIDER_VERSIONS.md)
- [Phase 8 provider integration change checklist](docs/PHASE8_PROVIDER_INTEGRATION_CHANGE_CHECKLIST.md)
- [Phase 8 decisions and open questions](docs/PHASE8_DECISIONS_AND_OPEN_QUESTIONS.md)
- [Phase 8 privacy impact review](docs/PHASE8_PRIVACY_IMPACT_REVIEW.md)
- [Phase 8 security threat review](docs/PHASE8_SECURITY_THREAT_REVIEW.md)
- [Phase 8 measurable acceptance criteria](docs/PHASE8_ACCEPTANCE_CRITERIA.md)
- [Phase 8 implementation notes and references](docs/PHASE8_IMPLEMENTATION_NOTES_AND_REFERENCES.md)
- [Phase 8 failure and recovery review](docs/PHASE8_FAILURE_AND_RECOVERY_REVIEW.md)
- [Phase 8 completion evidence and lessons](docs/PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md)
- [Phase 9 privacy impact review](docs/PHASE9_PRIVACY_IMPACT_REVIEW.md)
- [Phase 9 security threat review](docs/PHASE9_SECURITY_THREAT_REVIEW.md)
- [Phase 9 measurable acceptance criteria](docs/PHASE9_ACCEPTANCE_CRITERIA.md)
- [Phase 9 implementation notes and references](docs/PHASE9_IMPLEMENTATION_NOTES_AND_REFERENCES.md)
- [Local development setup](docs/LOCAL_DEVELOPMENT_SETUP.md)
- [Code quality configuration](docs/CODE_QUALITY_CONFIGURATION.md)
- [Static type-check configuration](docs/TYPE_CHECK_CONFIGURATION.md)
- [Dependency management and lockfiles](docs/DEPENDENCY_MANAGEMENT.md)
- [Project tracker workbook](outputs/archie_project_tracker/ARCHIE_Project_Tracker.xlsx)
- [Phase 3 completion evidence and lessons](docs/PHASE3_COMPLETION_EVIDENCE.md)

## Development

See [Local Development Setup](docs/LOCAL_DEVELOPMENT_SETUP.md) for the supported Windows toolchain, locked dependency installation, available checks, and current local API/web-app setup. Do not put API keys, tokens, credentials, or personal data in the repository. See [`.gitignore`](.gitignore) for excluded local files.

## License

A.R.C.H.I.E. is licensed under the MIT License. See [`LICENSE`](LICENSE). Third-party dependencies and assets may have separate licenses.
