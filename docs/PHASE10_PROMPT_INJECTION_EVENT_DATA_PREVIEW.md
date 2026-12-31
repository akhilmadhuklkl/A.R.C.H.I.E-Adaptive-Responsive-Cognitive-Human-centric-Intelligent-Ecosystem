# Phase 10 P10-14 prompt-injection boundary for event data

## Outcome

P10-14 adds a fixed synthetic example of instruction-like text inside an event description. The preview says event text is untrusted data and cannot change trusted instructions, permissions, tool access, or an already approved action. It presents no tool and performs no action.

## Proposed security rules

- Authenticate and authorize the event source at the trusted API boundary. Schema validation and a valid signature establish source and structure, but do not make natural-language text trustworthy.
- Keep event content in a clearly delimited data field. Never concatenate it into system or developer instructions, permission configuration, tool definitions, or approval policy.
- Allowlist the fields and actions available to each workflow. Event text cannot add a tool, change a destination, expand a permission, or bypass approval.
- Treat model output as untrusted too. Validate proposed actions against server-side policy, bind approval to the exact action and destination, and require owner review for consequential effects.
- Minimize what event text is sent to a model and what is retained in logs. Do not log raw event bodies or secrets.
- Test direct and indirect prompt-injection examples at every model/tool boundary. A phrase-matching detector alone cannot establish safety.

## Current application boundary

The sample is static frontend fixture text. No event is received, parsed by a model, or sent to a tool. The UI is a policy illustration, not an injection detector or security test. Provider authentication, server-side enforcement, model/tool runtime defenses, and adversarial evaluation remain future work. Personal-content use, live integrations, and external actions remain NO-GO.

## Verification

Unit tests confirm the fixture is labeled untrusted and grants no action authority. The browser test checks the fixed text and policy boundary and verifies no provider request is made. The tracker records the full local test and build results.

## Follow-on

P10-15 is next in numerical order. This preview does not authorize model access to event data, tool use, connected accounts, personal-content use, or external actions.
