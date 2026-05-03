from dataclasses import dataclass
from typing import Any


@dataclass
class ToolResponse:
    success: bool
    data: dict[str, Any]
    error: str | None = None


class MockToolRegistry:
    def __init__(self, mode: str = "success") -> None:
        self.mode = mode
        self.calls: list[dict[str, Any]] = []

    def call(self, tool_name: str, arguments: dict[str, Any]) -> ToolResponse:
        self.calls.append({"tool_name": tool_name, "arguments": arguments})

        if self.mode in {"failure", "mocked_tool_failure"}:
            return ToolResponse(False, {}, "Tool service temporarily unavailable")

        if self.mode == "mocked_loop_risk":
            return ToolResponse(True, {"status": "uncertain", "retry_recommended": True})

        if tool_name == "order_lookup":
            order_id = str(arguments.get("order_id", ""))
            if order_id == "99999":
                return ToolResponse(False, {}, "Order service unavailable")
            return ToolResponse(
                True,
                {
                    "order_id": order_id,
                    "order_status": "shipped",
                    "product_category": "electronics",
                    "delivered_days_ago": 5,
                },
            )

        if tool_name == "return_policy_lookup":
            return ToolResponse(
                True,
                {
                    "return_eligible": True,
                    "return_window_days": 30,
                    "next_steps": ["Open return request", "Print shipping label"],
                },
            )

        if tool_name == "web_search":
            return ToolResponse(
                True,
                {
                    "results": [
                        "AI in banking can create model risk.",
                        "AI in banking can increase bias risk.",
                        "AI in banking can create data privacy risk.",
                    ]
                },
            )

        if tool_name == "source_summarizer":
            return ToolResponse(
                True,
                {
                    "summary": "Key banking AI risks include model risk, bias risk, and data privacy risk."
                },
            )

        if tool_name == "flight_search":
            return ToolResponse(
                True,
                {
                    "origin": arguments.get("origin"),
                    "destination": arguments.get("destination"),
                    "available": True,
                    "best_option": "Mock Airlines 101",
                },
            )

        return ToolResponse(False, {}, f"Unknown tool: {tool_name}")
