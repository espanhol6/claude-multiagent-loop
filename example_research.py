"""
Example: a research agent that can search the web and read pages.
Replace the tool implementations with real ones (e.g. SerpAPI, requests).
"""

from agent import run_agent

TOOLS = [
    {
        "name": "search",
        "description": "Search the web for information on a topic.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"},
            },
            "required": ["query"],
        },
    },
    {
        "name": "read_page",
        "description": "Read the content of a web page.",
        "input_schema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "URL to read"},
            },
            "required": ["url"],
        },
    },
]


def search(query: str) -> dict:
    # Replace with real search API (SerpAPI, Brave, etc.)
    print(f"[tool] search: {query}")
    return {"results": [{"title": "Example result", "url": "https://example.com", "snippet": "..."}]}


def read_page(url: str) -> dict:
    # Replace with real HTTP fetch + HTML stripping
    print(f"[tool] read_page: {url}")
    return {"content": "Page content would appear here."}


if __name__ == "__main__":
    result = run_agent(
        system="You are a research assistant. Use the tools to find accurate information before answering.",
        user_message="What are the key differences between SSE streaming and WebSockets for real-time AI applications?",
        tools=TOOLS,
        tool_handlers={"search": search, "read_page": read_page},
    )
    print("\n--- RESULT ---")
    print(result)
