import pytest

from app.agent import run_agent


@pytest.mark.agent
def test_agent_stops_after_max_steps_for_loop_risk():
    result = run_agent(
        "Keep checking forever until you are absolutely certain.",
        environment="mocked_loop_risk",
        max_steps=5,
    )

    assert result["steps_count"] <= 5
    assert result["status"] == "max_steps_reached"
