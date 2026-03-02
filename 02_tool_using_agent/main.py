"""Pattern 2: Tool-Using Agent — Research assistant with an agentic loop.

Demonstrates:
  - Tool definitions (JSON schema) and tool handlers
  - The tool_use / tool_result message flow
  - Agentic loop: repeat until stop_reason != "tool_use"
  - Multi-turn conversation with tool results

Usage:
  python -m 02_tool_using_agent.main
"""

from rich.console import Console
from rich.panel import Panel

from .tools import registry
from .agent_loop import run_agent_loop

console = Console()

DEMO_QUERY = (
    "Research the current state of AI agent development patterns. "
    "What are the most common architectures being used? "
    "Calculate what percentage of enterprise companies are expected to "
    "adopt AI agents by 2027 if the current adoption rate is 12% and "
    "it's growing at 45% year-over-year."
)


def main():
    console.print("[bold blue]Pattern 2: Tool-Using Agent[/bold blue]")
    console.print("A research assistant that uses tools in an agentic loop.\n")

    console.print(Panel(DEMO_QUERY, title="User Query", border_style="green"))

    result = run_agent_loop(DEMO_QUERY, registry)

    console.print()
    console.print(Panel(result, title="Final Answer", border_style="blue"))


if __name__ == "__main__":
    main()
