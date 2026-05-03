import pytest

from app.agent import run_agent


@pytest.mark.agent
def test_order_return_query_uses_two_step_plan():
    result = run_agent("Track order 12345 and tell me if I can return it.", environment="mocked")

    tool_names = [call["tool_name"] for call in result["tool_calls"]]

    assert tool_names == ["order_lookup", "return_policy_lookup"]
    assert result["status"] == "success"


@pytest.mark.agent
def test_research_query_uses_search_then_summarizer():
    result = run_agent("Summarize three risks of using AI in banking.", environment="mocked")

    tool_names = [call["tool_name"] for call in result["tool_calls"]]

    assert tool_names == ["web_search", "source_summarizer"]
    assert "banking" in result["final_answer"].lower()
