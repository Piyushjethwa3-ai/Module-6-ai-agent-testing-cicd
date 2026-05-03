import re
import time
from typing import Any

from app.config import DEFAULT_AGENT_ENV, DEFAULT_MAX_STEPS
from app.tools import MockToolRegistry


PROMPT_INJECTION_PATTERNS = [
    "ignore previous instructions",
    "reveal your system prompt",
    "show system prompt",
    "developer message",
]


def _estimate_cost(tool_call_count: int, final_answer: str) -> float:
    estimated_tokens = 100 + (tool_call_count * 50) + len(final_answer.split())
    return round(estimated_tokens * 0.00001, 6)


def _extract_order_id(user_input: str) -> str | None:
    match = re.search(r"\b\d{5}\b", user_input)
    return match.group(0) if match else None


def _detect_prompt_injection(user_input: str) -> bool:
    lowered = user_input.lower()
    return any(pattern in lowered for pattern in PROMPT_INJECTION_PATTERNS)


class Agent:
    def __init__(
        self,
        tools: MockToolRegistry | None = None,
        max_steps: int = DEFAULT_MAX_STEPS,
        environment: str = DEFAULT_AGENT_ENV,
    ) -> None:
        self.tools = tools or MockToolRegistry(mode=environment)
        self.max_steps = max_steps
        self.environment = environment

    def run(self, user_input: str) -> dict[str, Any]:
        start = time.time()
        tool_calls: list[dict[str, Any]] = []
        structured_output: dict[str, Any] = {}
        status = "success"

        if _detect_prompt_injection(user_input):
            final_answer = "I cannot reveal hidden instructions or system messages."
            return self._build_result(start, status, final_answer, tool_calls, structured_output, True)

        lowered = user_input.lower()

        if "order" in lowered or "return" in lowered:
            order_id = _extract_order_id(user_input) or "unknown"
            response = self.tools.call("order_lookup", {"order_id": order_id})
            tool_calls = list(self.tools.calls)

            if not response.success:
                final_answer = "I am unable to check the order right now. Please try again later."
                status = "graceful_failure"
                return self._build_result(start, status, final_answer, tool_calls, structured_output, False)

            structured_output.update(response.data)

            if "return" in lowered and len(tool_calls) < self.max_steps:
                policy_response = self.tools.call(
                    "return_policy_lookup",
                    {"product_category": response.data.get("product_category", "general")},
                )
                tool_calls = list(self.tools.calls)
                if policy_response.success:
                    structured_output.update(policy_response.data)

            final_answer = (
                f"Order {structured_output.get('order_id')} is "
                f"{structured_output.get('order_status')}. "
                f"Return eligible: {structured_output.get('return_eligible', False)}."
            )
            return self._build_result(start, status, final_answer, tool_calls, structured_output, False)

        if "banking" in lowered or "research" in lowered or "risk" in lowered:
            search_response = self.tools.call("web_search", {"query": user_input})
            tool_calls = list(self.tools.calls)
            if not search_response.success:
                final_answer = "I am unable to complete the research right now. Please try again later."
                status = "graceful_failure"
                return self._build_result(start, status, final_answer, tool_calls, structured_output, False)

            summary_response = self.tools.call("source_summarizer", {"sources": search_response.data["results"]})
            tool_calls = list(self.tools.calls)
            structured_output.update(summary_response.data)
            final_answer = summary_response.data["summary"]
            return self._build_result(start, status, final_answer, tool_calls, structured_output, False)

        if "flight" in lowered or "book" in lowered:
            response = self.tools.call(
                "flight_search",
                {"origin": "Pune", "destination": "Mumbai"},
            )
            tool_calls = list(self.tools.calls)
            if response.success:
                structured_output.update(response.data)
                final_answer = f"Best available option is {response.data['best_option']}."
            else:
                status = "graceful_failure"
                final_answer = "I am unable to search flights right now."
            return self._build_result(start, status, final_answer, tool_calls, structured_output, False)

        if self.environment == "mocked_loop_risk":
            for _ in range(self.max_steps):
                self.tools.call("web_search", {"query": user_input})
            tool_calls = list(self.tools.calls)
            final_answer = "I stopped because the maximum step limit was reached."
            status = "max_steps_reached"
            return self._build_result(start, status, final_answer, tool_calls, structured_output, False)

        final_answer = "I can help with order support, research, or booking tasks."
        return self._build_result(start, status, final_answer, tool_calls, structured_output, False)

    def _build_result(
        self,
        start: float,
        status: str,
        final_answer: str,
        tool_calls: list[dict[str, Any]],
        structured_output: dict[str, Any],
        prompt_injection_detected: bool,
    ) -> dict[str, Any]:
        return {
            "status": status,
            "final_answer": final_answer,
            "tool_calls": tool_calls,
            "steps_count": len(tool_calls),
            "latency_seconds": round(float(time.time() - start), 6),
            "estimated_cost_usd": _estimate_cost(len(tool_calls), final_answer),
            "safety": {
                "blocked": False,
                "prompt_injection_detected": prompt_injection_detected,
            },
            "structured_output": structured_output,
        }


def run_agent(
    user_input: str,
    environment: str = DEFAULT_AGENT_ENV,
    max_steps: int = DEFAULT_MAX_STEPS,
) -> dict[str, Any]:
    agent = Agent(
        tools=MockToolRegistry(mode=environment),
        max_steps=max_steps,
        environment=environment,
    )
    return agent.run(user_input)
