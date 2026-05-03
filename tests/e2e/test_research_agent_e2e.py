import pytest

from app.agent import run_agent


@pytest.mark.e2e
def test_research_agent_e2e(load_json_file):
    scenarios = load_json_file("test_data/e2e_scenarios.json")
    scenario = next(item for item in scenarios if item["id"] == "research_agent_001")

    result = run_agent(scenario["user_input"], environment="mocked")

    tool_names = [call["tool_name"] for call in result["tool_calls"]]
    final_answer = result["final_answer"].lower()

    assert result["status"] == scenario["expected_status"]
    assert result["steps_count"] <= scenario["max_steps"]
    assert all(tool in tool_names for tool in scenario["expected_tools"])
    assert all(required_text in final_answer for required_text in scenario["must_include"])
