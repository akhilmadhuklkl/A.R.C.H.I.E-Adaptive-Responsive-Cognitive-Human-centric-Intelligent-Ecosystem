"""Bounded validation for untrusted structured model output."""

import json

from pydantic import BaseModel, ValidationError

_MAX_STRUCTURED_OUTPUT_BYTES = 65_536


class StructuredOutputValidationError(ValueError):
    """Raised when model-produced JSON is malformed or fails its declared schema."""


def validate_structured_output[StructuredModel: BaseModel](
    content: str,
    schema: type[StructuredModel],
    *,
    max_bytes: int = _MAX_STRUCTURED_OUTPUT_BYTES,
) -> StructuredModel:
    """Parse bounded JSON and strictly validate it without exposing model text in errors.

    This utility validates data only. Its result never authorizes an external action.
    """
    if max_bytes < 1:
        raise ValueError("max_bytes must be positive")
    try:
        encoded = content.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        raise StructuredOutputValidationError("structured output is not valid UTF-8 text") from None
    if len(encoded) > max_bytes:
        raise StructuredOutputValidationError("structured output exceeds the configured size limit")

    try:
        parsed = json.loads(
            content,
            object_pairs_hook=_unique_object,
            parse_constant=_reject_nonstandard_number,
        )
    except json.JSONDecodeError, ValueError, RecursionError:
        raise StructuredOutputValidationError("structured output is not valid JSON") from None

    try:
        return schema.model_validate(parsed, strict=True)
    except ValidationError:
        raise StructuredOutputValidationError(
            "structured output does not match its declared schema"
        ) from None


def _unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    """Reject duplicate object keys instead of silently keeping one value."""
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate object key")
        result[key] = value
    return result


def _reject_nonstandard_number(value: str) -> None:
    """Reject JavaScript-style NaN and Infinity tokens accepted by Python's decoder."""
    del value
    raise ValueError("non-standard JSON number")
