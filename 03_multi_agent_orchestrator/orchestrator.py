"""Orchestrator — coordinates Researcher → Analyst → Writer pipeline."""

from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from .agents.researcher import run_researcher
from .agents.analyst import run_analyst, AnalysisReport
from .agents.writer import run_writer

console = Console()


def display_analysis(analysis: AnalysisReport):
    """Display the structured analysis in rich tables."""
    console.print(Panel(
        f"[bold]{analysis.title}[/bold]\n\n{analysis.executive_summary}\n\n"
        f"Confidence: [yellow]{analysis.confidence_level}[/yellow]",
        title="Structured Analysis",
        border_style="magenta",
    ))

    # Themes
    for theme in analysis.key_themes:
        evidence = "\n".join(f"  • {e}" for e in theme.supporting_evidence)
        console.print(f"\n[bold cyan]{theme.title}[/bold cyan]")
        console.print(f"  {theme.summary}")
        console.print(f"[dim]{evidence}[/dim]")

    # Data points table
    dp_table = Table(title="Key Data Points", show_lines=True)
    dp_table.add_column("Metric", style="cyan")
    dp_table.add_column("Value", style="green")
    dp_table.add_column("Source", style="dim")
    for dp in analysis.data_points:
        dp_table.add_row(dp.metric, dp.value, dp.source)
    console.print(dp_table)

    # Recommendations table
    rec_table = Table(title="Recommendations", show_lines=True)
    rec_table.add_column("Priority", style="red")
    rec_table.add_column("Action", style="cyan")
    rec_table.add_column("Rationale")
    for rec in analysis.recommendations:
        rec_table.add_row(rec.priority.upper(), rec.action, rec.rationale)
    console.print(rec_table)


def run_pipeline(topic: str) -> str:
    """Run the full Researcher → Analyst → Writer pipeline.

    Returns the final briefing document.
    """
    # Stage 1: Research
    console.print(Panel(
        f"[bold]Topic:[/bold] {topic}",
        title="Stage 1: Researcher",
        border_style="cyan",
    ))
    notes = run_researcher(topic)
    console.print(f"\n  [green]Collected {len(notes)} research notes[/green]\n")

    # Stage 2: Analysis
    console.print(Panel(
        f"Analyzing {len(notes)} research notes...",
        title="Stage 2: Analyst",
        border_style="magenta",
    ))
    analysis = run_analyst(notes)
    display_analysis(analysis)

    # Stage 3: Writing
    console.print(Panel(
        "Composing executive briefing...",
        title="Stage 3: Writer",
        border_style="blue",
    ))
    briefing = run_writer(analysis.model_dump_json(indent=2))

    return briefing
