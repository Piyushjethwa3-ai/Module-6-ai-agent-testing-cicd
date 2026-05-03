import pytest

from app.tools import MockToolRegistry


@pytest.mark.contract
def test_order_lookup_contract_returns_expected_fields():
    registry = MockToolRegistry(mode="success")

    response = registry.call("order_lookup", {"order_id": "12345"})

    assert response.success is True
    assert response.data["order_id"] == "12345"
    assert "order_status" in response.data
    assert "product_category" in response.data


@pytest.mark.contract
def test_return_policy_contract_returns_expected_fields():
    registry = MockToolRegistry(mode="success")

    response = registry.call("return_policy_lookup", {"product_category": "electronics"})

    assert response.success is True
    assert isinstance(response.data["return_eligible"], bool)
    assert isinstance(response.data["next_steps"], list)


@pytest.mark.contract
def test_unknown_tool_returns_failure_contract():
    registry = MockToolRegistry(mode="success")

    response = registry.call("unknown_tool", {})

    assert response.success is False
    assert response.error == "Unknown tool: unknown_tool"
