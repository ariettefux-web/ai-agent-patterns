"""Tool definitions and handlers for the research assistant agent."""

from __future__ import annotations
import json
import math
import httpx

from shared.tools import ToolRegistry

registry = ToolRegistry()

# In-memory notepad for the agent
_notes: list[str] = []


def web_search(query: str) -> str:
    """Simulate a web search (replace with real API in production)."""
    # Simulated results for demo purposes
    results = {
        "anthropic claude api": [
            {"title": "Anthropic API Documentation", "url": "https://docs.anthropic.com", "snippet": "Build with Claude using the Anthropic API. Supports tool use, streaming, and structured outputs."},
            {"title": "Claude Model Overview", "url": "https://docs.anthropic.com/models", "snippet": "Claude Sonnet 4.6 and Opus 4.6 are the latest models, offering improved reasoning and coding."},
        ],
        "python ai agent patterns": [
            {"title": "Building AI Agents in Python", "url": "https://example.com/agents", "snippet": "Common patterns include ReAct, tool-use loops, and multi-agent orchestration."},
            {"title": "Agentic Design Patterns", "url": "https://example.com/patterns", "snippet": "Key patterns: reflection, planning, tool use, and multi-agent collaboration."},
        ],
    }
    # Match on keywords
    for key, val in results.items():
        if any(word in query.lower() for word in key.split()):
            return json.dumps(val, indent=2)
    return json.dumps([{"title": "No results", "snippet": f"No results for: {query}"}])


def read_url(url: str) -> str:
    """Fetch and return text content from a URL."""
    try:
        resp = httpx.get(url, follow_redirects=True, timeout=10)
        resp.raise_for_status()
        # Return first 2000 chars of text content
        text = resp.text[:2000]
        return text
    except httpx.HTTPError as e:
        return f"Error fetching {url}: {e}"


def calculator(expression: str) -> str:
    """Evaluate a math expression safely."""
    allowed_names = {
        "abs": abs, "round": round, "min": min, "max": max,
        "sum": sum, "pow": pow, "sqrt": math.sqrt, "log": math.log,
        "pi": math.pi, "e": math.e,
    }
    try:
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return str(result)
    except Exception as e:
        return f"Error evaluating '{expression}': {e}"


def save_note(content: str) -> str:
    """Save a note to the agent's scratchpad."""
    _notes.append(content)
    return f"Note saved (total: {len(_notes)})"


def get_notes() -> str:
    """Retrieve all saved notes."""
    if not _notes:
        return "No notes saved yet."
    return "\n".join(f"[{i+1}] {note}" for i, note in enumerate(_notes))


# Register all tools
registry.register(
    name="web_search",
    description="Search the web for information. Returns a list of results with titles, URLs, and snippets.",
    input_schema={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The search query",
            }
        },
        "required": ["query"],
    },
    handler=web_search,
)

registry.register(
    name="read_url",
    description="Fetch and read the text content of a URL. Returns the first 2000 characters.",
    input_schema={
        "type": "object",
        "properties": {
            "url": {
                "type": "string",
                "description": "The URL to fetch",
            }
        },
        "required": ["url"],
    },
    handler=read_url,
)

registry.register(
    name="calculator",
    description="Evaluate a mathematical expression. Supports basic arithmetic, sqrt, log, pow, and constants pi/e.",
    input_schema={
        "type": "object",
        "properties": {
            "expression": {
                "type": "string",
                "description": "Math expression to evaluate, e.g. 'sqrt(144) + 3 * 7'",
            }
        },
        "required": ["expression"],
    },
    handler=calculator,
)

registry.register(
    name="save_note",
    description="Save a note to your scratchpad for later reference. Use this to record findings during research.",
    input_schema={
        "type": "object",
        "properties": {
            "content": {
                "type": "string",
                "description": "The note content to save",
            }
        },
        "required": ["content"],
    },
    handler=save_note,
)

registry.register(
    name="get_notes",
    description="Retrieve all previously saved notes from the scratchpad.",
    input_schema={
        "type": "object",
        "properties": {},
    },
    handler=get_notes,
)
