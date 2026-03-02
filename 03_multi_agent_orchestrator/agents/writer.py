"""Writer agent — produces a polished briefing document via streaming."""

from __future__ import annotations

from rich.console import Console
from rich.panel import Panel

from shared.client import get_client

console = Console()

# Use Opus for the writer — benefits from deeper reasoning for synthesis
WRITER_MODEL = "claude-opus-4-6"

SYSTEM_PROMPT = """\
You are an expert briefing writer. Given a structured analysis, produce a \
polished executive briefing document. Use clear headings, bullet points, \
and highlight key numbers. Write for a VP-level technical audience. \
Keep it concise but comprehensive — aim for 400-600 words.\
"""


def run_writer(analysis_json: str) -> str:
    """Run the writer agent with streaming output. Returns the full document."""
    client = get_client()

    console.print("  [dim]Writer composing briefing (streaming)...[/dim]\n")

    output_parts: list[str] = []

    with client.messages.stream(
        model=WRITER_MODEL,
        max_tokens=4096,
        thinking={"type": "adaptive"},
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": (
                    "Write an executive briefing based on this analysis:\n\n"
                    f"{analysis_json}"
                ),
            }
        ],
    ) as stream:
        current_type = None
        for event in stream:
            if event.type == "content_block_start":
                if event.content_block.type == "thinking":
                    current_type = "thinking"
                    console.print("[dim italic]  (thinking...)[/dim italic]", end="")
                elif event.content_block.type == "text":
                    current_type = "text"
                    if output_parts:
                        console.print()  # newline after thinking
            elif event.type == "content_block_delta":
                if event.delta.type == "text_delta":
                    output_parts.append(event.delta.text)
                    console.print(event.delta.text, end="", highlight=False)
            elif event.type == "content_block_stop":
                if current_type == "thinking":
                    console.print("[dim italic] done[/dim italic]")

    console.print()
    return "".join(output_parts)
