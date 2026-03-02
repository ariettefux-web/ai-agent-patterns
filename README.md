# AI Agent Patterns

Practical patterns for building AI agents with the [Anthropic Claude API](https://docs.anthropic.com) in Python. Three progressively complex examples demonstrating real-world agent architectures.

## Patterns

| # | Pattern | Level | API Features | Description |
|---|---------|-------|--------------|-------------|
| 1 | [Structured Extractor](01_structured_extractor/) | Beginner | `messages.parse()`, Pydantic | Extract typed data from unstructured text |
| 2 | [Tool-Using Agent](02_tool_using_agent/) | Intermediate | Tool use, agentic loop | Research assistant with search, calc, notepad |
| 3 | [Multi-Agent Orchestrator](03_multi_agent_orchestrator/) | Advanced | All + streaming, thinking | Researcher → Analyst → Writer pipeline |

## Quick Start

```bash
# Clone and install
git clone https://github.com/YOUR_USERNAME/ai-agent-patterns.git
cd ai-agent-patterns
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Configure API key
cp .env.example .env
# Edit .env with your ANTHROPIC_API_KEY

# Run any pattern
python -m 01_structured_extractor.main
python -m 02_tool_using_agent.main
python -m 03_multi_agent_orchestrator.main
```

## Requirements

- Python 3.11+
- Anthropic API key ([get one here](https://console.anthropic.com/))

## Project Structure

```
ai-agent-patterns/
├── shared/                          # Shared utilities
│   ├── client.py                    # Anthropic client factory
│   └── tools.py                     # Tool dispatch registry
├── 01_structured_extractor/         # Pattern 1: Structured outputs
│   ├── main.py
│   ├── models.py                    # Pydantic models
│   └── sample_data/
│       └── earnings_call.txt
├── 02_tool_using_agent/             # Pattern 2: Agentic tool loop
│   ├── main.py
│   ├── tools.py                     # Tool definitions + handlers
│   └── agent_loop.py               # Core agentic loop
├── 03_multi_agent_orchestrator/     # Pattern 3: Multi-agent pipeline
│   ├── main.py
│   ├── orchestrator.py              # Pipeline coordination
│   └── agents/
│       ├── researcher.py            # Tool-using research agent
│       ├── analyst.py               # Structured output analysis
│       └── writer.py               # Streaming report writer
├── requirements.txt
├── .env.example
└── .gitignore
```

## Key API Patterns Demonstrated

### Structured Outputs (Pattern 1)
```python
response = client.messages.parse(
    model="claude-sonnet-4-6",
    messages=[...],
    output_format=MyPydanticModel,
)
result = response.parsed_output  # Validated Pydantic instance
```

### Agentic Tool Loop (Pattern 2)
```python
while True:
    response = client.messages.create(model=..., tools=..., messages=messages)
    if response.stop_reason == "end_turn":
        break
    # Execute tool calls, append results, re-invoke
```

### Streaming with Adaptive Thinking (Pattern 3)
```python
with client.messages.stream(
    model="claude-opus-4-6",
    thinking={"type": "adaptive"},
    messages=[...],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
```
