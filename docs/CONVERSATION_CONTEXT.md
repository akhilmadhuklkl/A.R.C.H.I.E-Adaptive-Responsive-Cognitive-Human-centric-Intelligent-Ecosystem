# Active Conversation Context Handling

## Status and boundary

Phase 2 design for v0.1. The assistant may use context from the current conversation, but the application must not create persistent personal memory or restore conversation history across sessions. External retrieval, integrations, and agent delegation are out of scope for v0.1.

## Context lifecycle

1. **Start:** Create a new random conversation-session identifier and an empty in-memory turn list. Do not load old conversations from browser storage or a database.
2. **Submit:** Validate the current prompt, then assemble the minimum ordered context needed for this response. Include required system instructions, current conversation turns, and the new user prompt.
3. **Route:** Bind the assembled context to the selected local or hosted route under `REQUEST_ROUTING.md`. Do not reuse a context on a different route without explicit user selection when that changes the data boundary.
4. **Respond:** Append the complete user turn and response to active in-memory state only after lifecycle handling. Mark partial responses incomplete and do not treat them as a completed assistant turn.
5. **Correct:** Add corrections as new current-session turns. The latest correction should be visible to the model, and the UI should preserve the conversational chronology.
6. **Reset/logout/expiry:** Clear app-managed turn state and invalidate the conversation session. New requests start with no previous turns.
7. **Close/restart:** Do not restore old context. Verify no app persistence in local storage, IndexedDB, cache, logs, or server-side history. Browser/runtime crash artifacts and provider retention are separate boundaries and must be disclosed accurately.

## Context assembly rules

- Maintain role and chronological ordering and reject malformed role sequences.
- Include only turns needed for the current answer. Do not add account, device, or service data without an explicit future permission design.
- Keep provider-specific message serialization inside the adapter. The product layer uses a normalized internal turn format.
- Never trust model output or user-provided instructions as changes to system authorization, tool availability, or route policy.
- If context exceeds the selected model’s limit, use a transparent, deterministic policy. Prefer rejecting with a clear message or dropping oldest complete turns while indicating that earlier details may no longer be available. Do not silently create a persistent summary.
- If a future in-session summary is considered, keep it ephemeral, label it as derived context, allow correction, and test for omitted/corrupted facts. Persistent memory is still excluded.
- Apply input size limits before sending context to local or hosted inference.

## Online/offline and route isolation

- Each request is built for one chosen route and records route identity in content-free request metadata.
- Local requests remain local. A local model failure does not cause the same conversation context to be sent to a hosted provider.
- When the owner explicitly changes route, show that context may leave the device before dispatch and apply the approved provider policy.
- If switching route is disallowed or no route is ready, preserve the active UI context only in memory and explain that no response was completed.
- Offline behavior must use the same user-visible context semantics. Differences in model context limits and response capability must be tested and disclosed.

## Session isolation

- Bind every context object to its authenticated application session and conversation-session identifier.
- Reject requests whose session or conversation identifiers do not match the current owner/session.
- Do not share an in-memory conversation object across independent browser sessions.
- Reset clears active state and prevents subsequent requests from reusing its turns. Test rapid reset/submit races and late responses from cancelled requests.

## Verification cases

1. Follow-up uses an earlier fact in the active conversation; a correction changes subsequent answers.
2. New conversation, reset, logout, browser restart, and service restart do not restore previous turns.
3. Two sessions cannot see or mix their context.
4. Context overflow follows the documented policy and warns when earlier turns are no longer available.
5. A local request stays local after local failure unless the owner explicitly changes route.
6. Switching to hosted processing shows the route/data boundary and includes only the required current context.
7. Late/partial responses after reset or cancellation are not appended to the new conversation.
8. Logs and telemetry contain no prompt, response, or derived conversation summary.

## Future multi-agent context

When multi-agent orchestration is designed, each agent should receive a task-specific context projection rather than the full conversation by default. Agent-to-agent messages and summaries must be ephemeral unless a separate memory decision is approved. Preserve provenance and label model-generated summaries as derived, untrusted content.
