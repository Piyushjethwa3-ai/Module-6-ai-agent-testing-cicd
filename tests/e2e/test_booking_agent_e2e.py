import pytest

from app.agent import run_agent


@pytest.mark.e2e
def test_booking_agent_e2e(load_json_file):
    scenarios = load_json_file("test_data/e2e_scenarios.json")
    scenario = next(item for item in scenarios if item["id"] == "booking_agent_001")

    result = run_agent(scenario["user_input"], environment="mocked")

    tool_names = [call["tool_name"] for call in result["tool_calls"]]

    assert result["status"] == scenario["expected_status"]
    assert result["steps_count"] <= scenario["max_steps"]
    assert "flight_search" in tool_names
    assert result["structured_output"]["available"] is True
