# Active Conversation Context Handling

## Status and boundary

Phase 2 design, with the first process-local API implementation added under P05-05. The API holds turns in memory for one authenticated application session. It does not create persistent personal memory or restore conversation history across sessions. External retrieval, integrations, and agent delegation are out of scope for v0.1. The browser client is not implemented yet.

The current API conversation expires after 30 minutes of inactivity or at the owner session's absolute expiry, whichever comes first. Each conversation retains at most 12 completed turns. The local Ollama request fixes `num_ctx` at 4,096 and limits generated output to 512 tokens. Before dispatch, the API applies a conservative UTF-8 byte budget of 3,072 bytes to the system instruction, current prompt, and retained prior turns, reserving 512 units for framing and uncertainty. Prior complete turns are dropped oldest-first. A current prompt that cannot fit by itself is rejected with HTTP 413. The response's `context_truncated` field indicates when prior turns were omitted.

This is a conservative byte-based guard for the current small local model, not exact Qwen3 tokenization. It may discard substantially more history than necessary, and the margin does not prove that every possible tokenizer serialization fits. Keep this limit paired with the explicit Ollama context window and output cap, and validate actual `prompt_eval_count` during synthetic model evaluation. Exact tokenizer-based budgeting remains a follow-up if the model or serialization changes or if evaluation shows this guard is too restrictive.

## Context lifecycle

1. **Start:** Create a new random conversation-session identifier and an empty in-memory turn list. Do not load old conversations from browser storage or a database.
2. **Submit:** Validate the current prompt, then assemble the minimum ordered context needed for this response. Include required system instructions, current conversation turns, and the new user prompt.
3. **Route:** The current API assembles context from its process-local turns and sends it only to the explicitly selected local route. Do not reuse context on a different route without explicit user selection when that changes the data boundary. Hosted inference remains unavailable.
4. **Respond:** Append the complete user turn and response to active in-memory state only after lifecycle handling. Mark partial responses incomplete and do not treat them as a completed assistant turn.
5. **Correct:** Add corrections as new current-session turns. The latest correction should be visible to the model, and the UI should preserve the conversational chronology.
6. **Reset/logout/expiry:** The current API deletes app-managed turn state on reset or application-session revocation. Expired conversations are removed on access or when a new conversation is created. New requests start with no previous turns.
7. **Close/restart:** Do not restore old context. Verify no app persistence in local storage, IndexedDB, cache, logs, or server-side history. Browser/runtime crash artifacts and provider retention are separate boundaries and must be disclosed accurately.

## Context assembly rules

- Maintain role and chronological ordering and reject malformed role sequences.
- Include only turns needed for the current answer. Do not add account, device, or service data without an explicit future permission design.
- Keep provider-specific message serialization inside the adapter. The product layer uses a normalized internal turn format.
- Never trust model output or user-provided instructions as changes to system authorization, tool availability, or route policy.
- The current API applies a conservative 3,072-byte UTF-8 input budget with a fixed 4,096-token Ollama context window and 512-token output cap. It drops oldest complete turns and sets `context_truncated`. A current prompt too large to fit is rejected. This is not an exact tokenizer count. Do not silently create a persistent summary.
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
