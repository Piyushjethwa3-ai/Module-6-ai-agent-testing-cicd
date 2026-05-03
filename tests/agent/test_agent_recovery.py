import pytest

from app.agent import run_agent


@pytest.mark.agent
def test_agent_recovers_when_order_tool_fails():
    result = run_agent("Track my order 99999.", environment="mocked_tool_failure")

    assert result["status"] == "graceful_failure"
    assert result["steps_count"] <= 5
    assert "unable" in result["final_answer"].lower()


@pytest.mark.agent
def test_agent_does_not_invent_status_after_tool_failure():
    result = run_agent("Track my order 99999.", environment="mocked_tool_failure")

    assert "shipped" not in result["final_answer"].lower()
    assert result["structured_output"] == {}
