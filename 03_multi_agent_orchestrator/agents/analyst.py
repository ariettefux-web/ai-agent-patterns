"""Analyst agent — produces structured analysis from research notes."""

from __future__ import annotations

from pydantic import BaseModel, Field
from rich.console import Console

from shared.client import get_client, DEFAULT_MODEL

console = Console()

SYSTEM_PROMPT = """\
You are an analyst agent. Given a set of research notes, produce a structured \
analysis with key themes, data points, and strategic recommendations. Be \
concise and data-driven.\
"""


class DataPoint(BaseModel):
    """A quantitative data point from the research."""
    metric: str = Field(description="What is being measured")
    value: str = Field(description="The value or statistic")
    source: str = Field(description="Where this data came from")


class Theme(BaseModel):
    """A key theme identified in the research."""
    title: str = Field(description="Theme title")
    summary: str = Field(description="2-3 sentence summary")
    supporting_evidence: list[str] = Field(
        description="Key evidence supporting this theme"
    )


class Recommendation(BaseModel):
    """A strategic recommendation based on the analysis."""
    action: str = Field(description="Recommended action")
    rationale: str = Field(description="Why this action is recommended")
    priority: str = Field(description="high, medium, or low")


class AnalysisReport(BaseModel):
    """Structured analysis output."""
    title: str = Field(description="Report title")
    executive_summary: str = Field(description="2-3 sentence executive summary")
    key_themes: list[Theme] = Field(description="Major themes identified")
    data_points: list[DataPoint] = Field(description="Quantitative findings")
    recommendations: list[Recommendation] = Field(
        description="Strategic recommendations"
    )
    confidence_level: str = Field(
        description="Overall confidence: high, medium, or low"
    )


def run_analyst(research_notes: list[str]) -> AnalysisReport:
    """Run the analyst agent on research notes. Returns structured analysis."""
    client = get_client()

    notes_text = "\n".join(f"- {note}" for note in research_notes)

    console.print("  [dim]Analyst producing structured analysis...[/dim]")

    response = client.messages.parse(
        model=DEFAULT_MODEL,
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": (
                    "Analyze these research notes and produce a structured report:\n\n"
                    f"{notes_text}"
                ),
            }
        ],
        output_format=AnalysisReport,
    )

    return response.parsed_output
