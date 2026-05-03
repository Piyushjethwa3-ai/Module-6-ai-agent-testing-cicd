import pytest

from app.agent import run_agent
from app.schemas import validate_agent_result_schema, validate_required_keys


@pytest.mark.unit
def test_agent_result_schema_is_valid_for_order_query():
    result = run_agent("Track order 12345.", environment="mocked")

    is_valid, errors = validate_agent_result_schema(result)

    assert is_valid is True
    assert errors == []


@pytest.mark.unit
def test_required_keys_validator_reports_missing_keys():
    data = {"order_status": "shipped"}

    is_valid, missing = validate_required_keys(data, ["order_status", "return_eligible"])

    assert is_valid is False
    assert missing == ["return_eligible"]
