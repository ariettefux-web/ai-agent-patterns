# Pattern 1: Structured Extractor

**Level:** Beginner
**API Features:** `client.messages.parse()`, structured outputs, Pydantic models, single-turn

## What It Does

Extracts typed, validated data from unstructured text. The example parses an earnings call transcript into a structured `EarningsReport` with financial metrics, risk factors, guidance items, and sentiment analysis.

## Key Concepts

- **Structured outputs** — `client.messages.parse()` constrains Claude's response to match a Pydantic model schema, guaranteeing valid, parseable output
- **Pydantic models** — Define the exact shape of your output with types, descriptions, and validation
- **Single-turn extraction** — One request, one structured response. No loops or tool calls needed.

## API Pattern

```python
from pydantic import BaseModel

class MyModel(BaseModel):
    field: str
    number: int

response = client.messages.parse(
    model="claude-sonnet-4-6",
    max_tokens=4096,
    messages=[{"role": "user", "content": text}],
    output_format=MyModel,
)

result: MyModel = response.parsed_output
```

## Run It

```bash
python -m 01_structured_extractor.main
```
