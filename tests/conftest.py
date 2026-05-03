import json
from pathlib import Path

import pytest

from app.agent import Agent
from app.tools import MockToolRegistry


PROJECT_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def mock_tool_registry():
    return MockToolRegistry(mode="success")


@pytest.fixture
def failing_tool_registry():
    return MockToolRegistry(mode="failure")


@pytest.fixture
def test_agent(mock_tool_registry):
    return Agent(tools=mock_tool_registry, max_steps=6, environment="test")


@pytest.fixture
def load_json_file():
    def _loader(relative_path: str):
        file_path = PROJECT_ROOT / relative_path
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    return _loader
