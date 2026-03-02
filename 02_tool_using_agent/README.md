# Pattern 2: Tool-Using Agent

**Level:** Intermediate
**API Features:** Tool definitions, tool_use/tool_result message flow, agentic loop, multi-turn

## What It Does

A research assistant agent that uses web search, URL reading, a calculator, and a notepad to answer complex questions. Demonstrates the core agentic loop pattern.

## Key Concepts

- **Tool definitions** — JSON schema describing each tool's name, purpose, and parameters
- **Agentic loop** — Keep calling the API until `stop_reason != "tool_use"`:
  1. Send messages + tool definitions
  2. Claude responds with `tool_use` blocks
  3. Execute the tools, collect results
  4. Append assistant response + `tool_result` messages
  5. Re-invoke. Repeat until `stop_reason == "end_turn"`
- **Tool dispatch** — Map tool names to handler functions via a registry

## API Pattern

```python
while True:
    response = client.messages.create(
        model="claude-sonnet-4-6",
        tools=tool_definitions,
        messages=messages,
    )

    if response.stop_reason == "end_turn":
        break

    # Execute tools, append results, loop
    messages.append({"role": "assistant", "content": response.content})
    tool_results = [execute(t) for t in tool_use_blocks]
    messages.append({"role": "user", "content": tool_results})
```

## Run It

```bash
python -m 02_tool_using_agent.main
```
