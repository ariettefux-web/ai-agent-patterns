"""Researcher agent — uses tools to gather information on a topic."""

from __future__ import annotations
import json

from rich.console import Console

from shared.client import get_client, DEFAULT_MODEL

console = Console()

SYSTEM_PROMPT = """\
You are a research agent. Your job is to gather comprehensive information \
on a given topic using your search and reading tools. Be thorough and \
methodical. Save all important findings using the save_note tool. Focus on \
facts, data points, and expert opinions.\
"""

TOOLS = [
    {
        "name": "web_search",
        "description": "Search the web for information.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"}
            },
            "required": ["query"],
        },
    },
    {
        "name": "save_note",
        "description": "Save a research finding for later use by downstream agents.",
        "input_schema": {
            "type": "object",
            "properties": {
                "content": {"type": "string", "description": "The finding to save"}
            },
            "required": ["content"],
        },
    },
]

# Simulated search results for the demo
_SEARCH_DB = {
    "ai": [
        {"title": "State of AI 2025", "snippet": "Enterprise AI adoption reached 35% in 2025. Agentic AI systems are the fastest-growing segment, with tool-using agents deployed in customer service, code generation, and research automation."},
        {"title": "AI Agent Architectures", "snippet": "The three dominant patterns are: (1) ReAct-style tool-using agents, (2) multi-agent orchestration systems, and (3) plan-and-execute architectures. Claude and GPT-4 lead in agent capabilities."},
        {"title": "Enterprise AI ROI Report", "snippet": "Companies deploying AI agents report 40% reduction in manual research tasks and 25% improvement in decision-making speed. The average ROI is 3.2x within the first year."},
    ],
    "default": [
        {"title": "General Research", "snippet": "AI and machine learning continue to transform industries globally."},
    ],
}


def _simulate_search(query: str) -> str:
    for key, results in _SEARCH_DB.items():
        if key in query.lower():
            return json.dumps(results, indent=2)
    return json.dumps(_SEARCH_DB["default"], indent=2)


def run_researcher(topic: str, max_turns: int = 10) -> list[str]:
    """Run the researcher agent. Returns a list of collected notes."""
    client = get_client()
    notes: list[str] = []
    messages = [{"role": "user", "content": f"Research this topic thoroughly: {topic}"}]

    for turn in range(max_turns):
        console.print(f"  [dim]Researcher turn {turn + 1}[/dim]")

        response = client.messages.create(
            model=DEFAULT_MODEL,
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )

        if response.stop_reason == "end_turn":
            break

        tool_use_blocks = [b for b in response.content if b.type == "tool_use"]
        messages.append({"role": "assistant", "content": response.content})

        tool_results = []
        for tool in tool_use_blocks:
            if tool.name == "web_search":
                result = _simulate_search(tool.input["query"])
                console.print(f"    [cyan]search:[/cyan] {tool.input['query']}")
            elif tool.name == "save_note":
                notes.append(tool.input["content"])
                result = f"Note saved ({len(notes)} total)"
                console.print(f"    [green]note:[/green] {tool.input['content'][:80]}...")
            else:
                result = f"Unknown tool: {tool.name}"

            tool_results.append({
                "type": "tool_result",
                "tool_use_id": tool.id,
                "content": result,
            })

        messages.append({"role": "user", "content": tool_results})

    return notes
