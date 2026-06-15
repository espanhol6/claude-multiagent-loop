"""
claude-multiagent-loop
A minimal, framework-free implementation of a multi-agent tool-calling loop
using the Anthropic Messages API natively.

No LangChain. No abstractions. Just the API.
"""

import json
from typing import Any, Callable
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-opus-4-8"
MAX_ROUNDS = 10


def run_agent(
    system: str,
    user_message: str,
    tools: list[dict],
    tool_handlers: dict[str, Callable],
    max_rounds: int = MAX_ROUNDS,
) -> str:
    """
    Run a tool-calling agent loop until Claude stops calling tools or
    max_rounds is reached.

    Args:
        system: System prompt
        user_message: Initial user message
        tools: List of tool definitions in Anthropic format
        tool_handlers: Dict mapping tool names to Python functions
        max_rounds: Maximum number of tool-calling rounds

    Returns:
        Final text response from Claude
    """
    messages = [{"role": "user", "content": user_message}]

    for round_num in range(max_rounds):
        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            system=system,
            tools=tools,
            messages=messages,
        )

        # Append assistant response to conversation
        messages.append({"role": "assistant", "content": response.content})

        # If Claude is done calling tools, return the final text
        if response.stop_reason == "end_turn":
            return _extract_text(response.content)

        # If Claude wants to use tools, execute them and continue
        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = _call_tool(block, tool_handlers)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(result),
                    })

            messages.append({"role": "user", "content": tool_results})
            continue

        break

    return _extract_text(response.content)


def _call_tool(block: Any, handlers: dict[str, Callable]) -> Any:
    """Execute a tool and return its result."""
    name = block.name
    inputs = block.input

    if name not in handlers:
        return {"error": f"Unknown tool: {name}"}

    try:
        return handlers[name](**inputs)
    except Exception as e:
        return {"error": str(e)}


def _extract_text(content: list) -> str:
    """Extract text blocks from a response content list."""
    return "\n".join(
        block.text for block in content
        if hasattr(block, "text")
    )
