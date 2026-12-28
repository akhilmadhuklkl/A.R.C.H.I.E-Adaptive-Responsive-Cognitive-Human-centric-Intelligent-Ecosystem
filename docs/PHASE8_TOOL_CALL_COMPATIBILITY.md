# Phase 8 tool-call compatibility

**Task:** P08-13  
**Status:** Provider-neutral proposal contract and synthetic tests complete  
**Tool execution:** Not implemented

## What was tested

The API defines `ToolCallProposal` for a bounded tool identifier and argument object, plus `ToolCallOutcome` for `proposed`, `refused`, and application-normalized `invalid` states. The models reject extra fields, use strict types, and enforce state-specific required fields. The generic structured-output validator from P08-12 can validate a provider-neutral JSON envelope against these schemas.

Tests use synthetic JSON only. They verify a proposal can be parsed, a refusal can be represented without a proposal, and malformed combinations, invalid identifiers, and unexpected fields fail validation. The current Ollama adapter does not request tool calls, and no provider-specific tool-call format is enabled or claimed compatible.

## Security and permission boundary

- A valid proposal is untrusted data. It is not a command and is not an authorization decision.
- No executor, tool registry, account integration, or external-action path is connected to these schemas.
- A future trusted application layer must resolve the proposed tool against an owner-approved allowlist, validate arguments against that tool’s own schema and bounds, check current identity and permissions, and request owner approval when required.
- The application must create and record an explicit execution decision separately from the model output. A model cannot set an `approved` field because extra fields are rejected.
- Refusal and invalid states are represented as data only. They do not trigger a retry, fallback, or alternate action.
- Unknown tool names and invalid arguments must fail closed and must never be passed to an executor.

## What this does not establish

These tests establish only that the synthetic provider-neutral proposal contract can be parsed and rejects invalid shapes. They do not prove any real provider’s tool-call protocol, argument quality, safety, or refusal behavior. They do not enable agentic execution, multi-agent orchestration, connected accounts, or personal-content use. The current provider capability remains unsupported for tool calls until a separate adapter task verifies a named provider and an authorized execution boundary.
