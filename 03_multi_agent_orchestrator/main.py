"""Pattern 3: Multi-Agent Orchestrator — Specialized agents produce a briefing.

Demonstrates:
  - Agent specialization (Researcher, Analyst, Writer)
  - Inter-agent context passing (notes → analysis → briefing)
  - All prior patterns combined: tool use, structured outputs, streaming
  - Extended thinking (adaptive) for deeper reasoning
  - Pipeline orchestration

Usage:
  python -m 03_multi_agent_orchestrator.main
"""

from rich.console import Console
from rich.panel import Panel

from .orchestrator import run_pipeline

console = Console()

DEMO_TOPIC = (
    "The current state and future trajectory of AI agent systems in enterprise "
    "software development — adoption rates, common architectures, ROI data, "
    "and strategic implications for engineering organizations."
)


def main():
    console.print("[bold blue]Pattern 3: Multi-Agent Orchestrator[/bold blue]")
    console.print(
        "Three specialized agents (Researcher → Analyst → Writer) "
        "produce an executive briefing.\n"
    )

    console.print(Panel(DEMO_TOPIC, title="Research Topic", border_style="green"))
    console.print()

    briefing = run_pipeline(DEMO_TOPIC)

    console.print()
    console.print(Panel(
        briefing,
        title="Final Executive Briefing",
        border_style="bold green",
    ))


if __name__ == "__main__":
    main()
