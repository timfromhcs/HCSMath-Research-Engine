"""Validate the JSON Schema subset used by the local tool registry."""
from __future__ import annotations

import math


def validate_arguments(arguments: dict, schema: dict) -> None:
    """Reject invalid arguments before a tool handler can have side effects."""
    if not isinstance(arguments, dict):
        raise ValueError("arguments must be an object")
    properties = schema.get("properties", {})
    for name in schema.get("required", ()):
        if name not in arguments:
            raise ValueError(f"missing required argument {name!r}")
    if schema.get("additionalProperties") is False:
        for name in arguments:
            if name not in properties:
                raise ValueError(f"unknown argument {name!r}")
    for name, value in arguments.items():
        if name in properties:
            _validate_value(value, properties[name], name)


def _validate_value(value, schema: dict, name: str) -> None:
    kind = schema.get("type")
    try:
        finite_number = type(value) in (int, float) and math.isfinite(value)
    except OverflowError:
        finite_number = False
    matches = {
        "string": isinstance(value, str),
        "integer": type(value) is int,
        "number": finite_number,
        "boolean": type(value) is bool,
        "array": isinstance(value, list),
    }
    if kind is not None and not matches.get(kind, False):
        raise ValueError(f"{name!r} must be {kind}")
    if "enum" in schema and value not in schema["enum"]:
        raise ValueError(f"{name!r} must be one of {schema['enum']}")
    if kind in ("integer", "number"):
        if "minimum" in schema and value < schema["minimum"]:
            raise ValueError(f"{name!r} is below its minimum")
        if "maximum" in schema and value > schema["maximum"]:
            raise ValueError(f"{name!r} exceeds its maximum")
    if kind == "string" and "maxLength" in schema and len(value) > schema["maxLength"]:
        raise ValueError(f"{name!r} exceeds maximum length {schema['maxLength']}")
    if kind == "array":
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            raise ValueError(f"{name!r} exceeds maximum items {schema['maxItems']}")
        if "items" in schema:
            for item in value:
                _validate_value(item, schema["items"], name + "[]")
