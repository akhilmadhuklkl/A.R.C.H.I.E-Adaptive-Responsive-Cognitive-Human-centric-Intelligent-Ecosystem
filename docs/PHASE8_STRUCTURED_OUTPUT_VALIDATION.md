# Phase 8 structured output validation

**Task:** P08-12  
**Status:** Bounded schema-validation utility implemented and synthetic-tested  
**Provider constrained-output support:** Unsupported by the current Ollama adapter

## Current boundary

P08-12 adds a trusted application-side validator for future structured workflows. `validate_structured_output` accepts a JSON text value and a Pydantic model schema, limits the input to 65,536 UTF-8 bytes by default, rejects malformed JSON, duplicate keys, and non-standard numeric values, then validates the parsed data with strict types. Schema validation errors are replaced with a generic safe message so raw model output and field values are not copied into the raised error text.

The current response request does not accept a response schema, and the Ollama adapter does not request constrained JSON output. The model capability metadata remains `unsupported` for structured output. The utility is a local validation building block and does not make the provider capable of following a schema. It is not wired into a public endpoint or current chat response path.

## Safety rules

- Model-produced JSON is untrusted data. A successful schema parse establishes shape and type only.
- Schema definitions for workflow use must reject unexpected fields and must apply bounds to strings, arrays, and numeric values.
- Validation does not grant permissions, execute a tool, approve a plan, prove a statement is true, or make a proposed action safe.
- A separate trusted application layer must authorize any downstream use and obtain the required owner approval.
- Invalid, oversized, duplicate-key, or schema-mismatched output fails validation. The validator does not repair it, retry generation, or change providers.
- No prompt, response, or parsed object is persisted or logged by this utility.

## Verification

Synthetic tests cover valid model-shaped JSON, malformed JSON, duplicate keys, extra fields, invalid types, non-standard numbers, byte-size limits, and safe generic validation errors. Tests do not call Ollama or a hosted provider. The provider capability remains explicitly unsupported until a separate adapter task adds constrained generation and verifies it against declared schemas.
