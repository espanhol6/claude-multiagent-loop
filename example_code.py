"""
Example: a coding agent that can read and write files.
"""

from pathlib import Path
from agent import run_agent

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
    {
        "name": "write_file",
        "description": "Write content to a file.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "File path to write"},
                "content": {"type": "string", "description": "Content to write"},
            },
            "required": ["path", "content"],
        },
    },
    {
        "name": "list_files",
        "description": "List files in a directory.",
        "input_schema": {
            "type": "object",
            "properties": {
                "directory": {"type": "string", "description": "Directory path"},
            },
            "required": ["directory"],
        },
    },
]


def read_file(path: str) -> dict:
    print(f"[tool] read_file: {path}")
    try:
        return {"content": Path(path).read_text()}
    except Exception as e:
        return {"error": str(e)}


def write_file(path: str, content: str) -> dict:
    print(f"[tool] write_file: {path}")
    try:
        Path(path).write_text(content)
        return {"success": True}
    except Exception as e:
        return {"error": str(e)}


def list_files(directory: str) -> dict:
    print(f"[tool] list_files: {directory}")
    try:
        files = [str(p) for p in Path(directory).iterdir()]
        return {"files": files}
    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    result = run_agent(
        system="You are a coding assistant. Use the file tools to understand the codebase before making changes.",
        user_message="Read agent.py and write a summary of what it does to summary.md",
        tools=TOOLS,
        tool_handlers={"read_file": read_file, "write_file": write_file, "list_files": list_files},
    )
    print("\n--- RESULT ---")
    print(result)
