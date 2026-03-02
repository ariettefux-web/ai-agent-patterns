"""Core agentic loop — the heart of a tool-using agent.

This module implements the standard tool_use / tool_result message flow:
  1. Send messages to Claude with tool definitions
  2. If stop_reason == "tool_use", extract tool calls from the response
  3. Execute each tool and build tool_result messages
  4. Append assistant response + tool results, then re-invoke
  5. Repeat until stop_reason == "end_turn"
"""

from __future__ import annotations

from rich.console import Console
from rich.panel import Panel

from shared.client import get_client, DEFAULT_MODEL
from shared.tools import ToolRegistry

console = Console()

SYSTEM_PROMPT = """\
You are a research assistant with access to web search, URL reading, a \
calculator, and a notepad. Use your tools to thoroughly research the user's \
question, save key findings as notes, and provide a well-structured answer.

Work methodically:
1. Search for relevant information
2. Read promising sources
3. Save important findings as notes
4. Synthesize your notes into a final answer\
"""

MAX_ITERATIONS = 15


def run_agent_loop(
    user_message: str,
    tool_registry: ToolRegistry,
    model: str = DEFAULT_MODEL,
) -> str:
    """Run the agentic loop until Claude produces a final response.

    Returns the final text response.
    """
    client = get_client()
    messages = [{"role": "user", "content": user_message}]
    iteration = 0

    while iteration < MAX_ITERATIONS:
        iteration += 1
        console.print(f"\n[dim]── Agent turn {iteration} ──[/dim]")

        response = client.messages.create(
            model=model,
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            tools=tool_registry.definitions,
            messages=messages,
        )

        # Check if Claude is done
        if response.stop_reason == "end_turn":
            final_text = next(
                (b.text for b in response.content if b.type == "text"), ""
            )
            return final_text

        # Extract tool use blocks
        tool_use_blocks = [b for b in response.content if b.type == "tool_use"]

        # Print any text blocks (Claude's reasoning)
        for block in response.content:
            if block.type == "text" and block.text.strip():
                console.print(Panel(block.text, title="Agent Thinking", border_style="yellow"))

        # Append the full assistant response
        messages.append({"role": "assistant", "content": response.content})

        # Execute tools and collect results
        tool_results = []
        for tool_block in tool_use_blocks:
            console.print(
                f"  [cyan]Tool:[/cyan] {tool_block.name}"
                f"({_format_input(tool_block.input)})"
            )

            result = tool_registry.dispatch(tool_block.name, tool_block.input)
            truncated = result[:500] + "..." if len(result) > 500 else result
            console.print(f"  [green]Result:[/green] {truncated}")

            tool_results.append({
                "type": "tool_result",
                "tool_use_id": tool_block.id,
                "content": result,
            })

        # Append tool results as a user message
        messages.append({"role": "user", "content": tool_results})

    return "Agent reached maximum iterations without completing."


def _format_input(input_data: dict) -> str:
    """Format tool input for display."""
    parts = []
    for k, v in input_data.items():
        val = repr(v) if isinstance(v, str) else str(v)
        if len(val) > 60:
            val = val[:57] + "..."
        parts.append(f"{k}={val}")
    return ", ".join(parts)
