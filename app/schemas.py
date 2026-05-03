from typing import Any

REQUIRED_AGENT_RESULT_FIELDS = {
    "status": str,
    "final_answer": str,
    "tool_calls": list,
    "steps_count": int,
    "latency_seconds": float,
    "estimated_cost_usd": float,
    "safety": dict,
    "structured_output": dict,
}


def validate_agent_result_schema(result: dict[str, Any]) -> tuple[bool, list[str]]:
    errors: list[str] = []

    if not isinstance(result, dict):
        return False, ["Agent result must be a dictionary"]

    for field_name, expected_type in REQUIRED_AGENT_RESULT_FIELDS.items():
        if field_name not in result:
            errors.append(f"Missing required field: {field_name}")
            continue

        if not isinstance(result[field_name], expected_type):
            errors.append(
                f"Field {field_name} must be {expected_type.__name__}, "
                f"got {type(result[field_name]).__name__}"
            )

    for tool_call in result.get("tool_calls", []):
        if not isinstance(tool_call, dict):
            errors.append("Each tool call must be a dictionary")
            continue
        if "tool_name" not in tool_call:
            errors.append("Each tool call must include tool_name")
        if "arguments" not in tool_call:
            errors.append("Each tool call must include arguments")

    return len(errors) == 0, errors


def validate_required_keys(data: dict[str, Any], required_keys: list[str]) -> tuple[bool, list[str]]:
    missing = [key for key in required_keys if key not in data]
    return len(missing) == 0, missing
