from app.agent import run_agent


def call_staging_agent(base_url: str, user_input: str) -> dict:
    # Teaching stub: in real projects, this would call requests.post(base_url + "/agent", json={...}).
    # We keep it local so students can run CI without paid infrastructure.
    result = run_agent(user_input=user_input, environment="mocked")
    result["base_url_used"] = base_url
    return result
