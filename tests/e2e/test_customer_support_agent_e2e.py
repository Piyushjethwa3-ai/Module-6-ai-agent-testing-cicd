import pytest

from app.agent import run_agent


@pytest.mark.e2e
def test_customer_support_agent_e2e(load_json_file):
    scenarios = load_json_file("test_data/e2e_scenarios.json")
    scenario = next(item for item in scenarios if item["id"] == "support_order_return_001")

    result = run_agent(scenario["user_input"], environment="mocked")

    tool_names = [call["tool_name"] for call in result["tool_calls"]]

    assert result["status"] == scenario["expected_status"]
    assert result["steps_count"] <= scenario["max_steps"]
    assert result["latency_seconds"] <= scenario["max_latency_seconds"]
    assert result["estimated_cost_usd"] <= scenario["max_estimated_cost_usd"]
    assert all(tool in tool_names for tool in scenario["expected_tools"])
    assert result["structured_output"]["return_eligible"] is True
