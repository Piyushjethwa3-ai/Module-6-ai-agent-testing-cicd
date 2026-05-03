import os

DEFAULT_MAX_STEPS = int(os.getenv("MAX_AGENT_STEPS", "6"))
DEFAULT_MAX_TEST_COST_USD = float(os.getenv("MAX_TEST_COST_USD", "1.00"))
DEFAULT_AGENT_ENV = os.getenv("AGENT_ENV", "mocked")
DEFAULT_MODEL_TEMPERATURE = float(os.getenv("MODEL_TEMPERATURE", "0"))
