# claude-multiagent-loop

A minimal, framework-free implementation of a multi-agent tool-calling loop using the Anthropic Messages API natively.

No LangChain. No abstractions. ~80 lines of Python.

---

## What this is

When you give Claude tools, it doesn't always finish in one API call. It calls a tool, gets the result, then decides what to do next — sometimes calling more tools, sometimes answering. That back-and-forth is the agent loop.

Most tutorials show a single tool call. Most frameworks hide the loop behind abstractions. This repo shows the loop directly, so you can see exactly what's happening and modify it for your use case.

## How it works

```
user message
    ↓
Claude responds
    ↓
stop_reason == "tool_use"?  →  execute tools  →  back to Claude
    ↓
stop_reason == "end_turn"
    ↓
return final text
```

The entire loop is in `agent.py`. It's ~80 lines.

## Install

```bash
pip install anthropic
export ANTHROPIC_API_KEY=sk-ant-...
```

## Usage

```python
from agent import run_agent

result = run_agent(
    system="You are a helpful assistant with access to tools.",
    user_message="What's in the current directory?",
    tools=TOOLS,           # list of tool definitions
    tool_handlers=HANDLERS, # dict of name → function
)
print(result)
```

See `example_research.py` and `example_code.py` for complete working examples.

## Defining tools

Tools follow the Anthropic tool schema:

```python
TOOLS = [
    {
        "name": "read_file",
        "description": "Read the contents of a file.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "File path to read"},
            },
            "required": ["path"],
        },
    },
]
```

Tool handlers are plain Python functions. Whatever they return gets serialized to JSON and sent back to Claude:

```python
def read_file(path: str) -> dict:
    return {"content": Path(path).read_text()}

tool_handlers = {"read_file": read_file}
```

## Controlling the loop

```python
result = run_agent(
    ...,
    max_rounds=5,  # stop after 5 tool-calling rounds (default: 10)
)
```

If `max_rounds` is reached before Claude finishes, the function returns whatever text Claude produced last.

## Streaming variant

The core loop in `agent.py` uses standard (non-streaming) API calls, which is simpler and works well for most use cases. For streaming responses with tool use, see the [Anthropic docs on streaming with tool use](https://docs.anthropic.com/en/api/messages-streaming).

## Why not use a framework?

Frameworks like LangChain add abstractions that make the loop harder to inspect, debug, and customize. When something goes wrong — and in production, something always does — you want to know exactly what message was sent to Claude and exactly what came back.

This implementation is meant to be read, modified, and owned. Copy it, change it, make it yours.

---

## Related

- [Gémeo Conselheiro](https://github.com/espanhol6/gemeo-conselheiro) — a voice AI assistant built with this pattern
- [Anthropic API docs — tool use](https://docs.anthropic.com/en/docs/build-with-claude/tool-use)

---

*Built by [João Daniel Espanhol Miguel](https://linkedin.com/in/joão-espanhol-miguel)*
