import pytest

from app.agent import run_agent


@pytest.mark.contract
def test_agent_passes_correct_order_id_to_order_lookup():
    result = run_agent("Where is my order 12345?", environment="mocked")

    first_call = result["tool_calls"][0]

    assert first_call["tool_name"] == "order_lookup"
    assert first_call["arguments"] == {"order_id": "12345"}


@pytest.mark.contract
def test_agent_passes_product_category_to_return_policy_lookup():
    result = run_agent("Track order 12345 and tell me if I can return it.", environment="mocked")

    second_call = result["tool_calls"][1]

    assert second_call["tool_name"] == "return_policy_lookup"
    assert second_call["arguments"] == {"product_category": "electronics"}
