"""Pattern 1: Structured Extractor — Extract typed data from unstructured text.

Demonstrates:
  - client.messages.parse() for structured outputs
  - Pydantic models as output schemas
  - Single-turn extraction from unstructured text

Usage:
  python -m 01_structured_extractor.main
"""

from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from shared.client import get_client, DEFAULT_MODEL
from .models import EarningsReport

console = Console()

SYSTEM_PROMPT = """\
You are a financial analyst AI. Extract structured data from earnings call \
transcripts. Be precise with numbers and conservative with sentiment \
assessments. Only include information explicitly stated in the transcript.\
"""


def extract_earnings_report(transcript: str) -> EarningsReport:
    """Extract a structured EarningsReport from a transcript."""
    client = get_client()

    response = client.messages.parse(
        model=DEFAULT_MODEL,
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": (
                    "Extract a structured earnings report from this transcript:\n\n"
                    f"{transcript}"
                ),
            }
        ],
        output_format=EarningsReport,
    )

    return response.parsed_output


def display_report(report: EarningsReport):
    """Render the extracted report using rich."""
    console.print()
    console.print(Panel(
        f"[bold]{report.company}[/bold] ({report.ticker}) — {report.quarter}\n\n"
        f"Sentiment: [{'green' if report.overall_sentiment.value == 'bullish' else 'red' if report.overall_sentiment.value == 'bearish' else 'yellow'}]"
        f"{report.overall_sentiment.value.upper()}[/]\n\n"
        f"{report.summary}",
        title="Earnings Report",
        border_style="blue",
    ))

    # Key Metrics table
    metrics_table = Table(title="Key Metrics", show_lines=True)
    metrics_table.add_column("Metric", style="cyan")
    metrics_table.add_column("Value", style="green")
    metrics_table.add_column("Period")
    metrics_table.add_column("YoY Change", style="yellow")
    for m in report.key_metrics:
        metrics_table.add_row(m.name, m.value, m.period, m.yoy_change or "—")
    console.print(metrics_table)

    # Risks table
    risks_table = Table(title="Risk Factors", show_lines=True)
    risks_table.add_column("Category", style="cyan")
    risks_table.add_column("Description")
    risks_table.add_column("Severity", style="red")
    for r in report.risks:
        risks_table.add_row(r.category, r.description, r.severity)
    console.print(risks_table)

    # Guidance table
    guidance_table = Table(title="Forward Guidance", show_lines=True)
    guidance_table.add_column("Metric", style="cyan")
    guidance_table.add_column("Outlook", style="green")
    for g in report.guidance:
        guidance_table.add_row(g.metric, g.outlook)
    console.print(guidance_table)


def main():
    console.print("[bold blue]Pattern 1: Structured Extractor[/bold blue]")
    console.print("Extracting structured data from an earnings call transcript...\n")

    transcript_path = Path(__file__).parent / "sample_data" / "earnings_call.txt"
    transcript = transcript_path.read_text()

    console.print(Panel(
        transcript[:300] + "...",
        title="Input Transcript (truncated)",
        border_style="dim",
    ))

    with console.status("[bold green]Extracting structured data..."):
        report = extract_earnings_report(transcript)

    display_report(report)


if __name__ == "__main__":
    main()
