# Pattern 3: Multi-Agent Orchestrator

**Level:** Advanced
**API Features:** Tool use, structured outputs, streaming, adaptive thinking, agent orchestration

## What It Does

Three specialized agents work in a pipeline to produce an executive briefing:

1. **Researcher** — Uses tools (search, notepad) to gather information
2. **Analyst** — Produces structured analysis (Pydantic) from research notes
3. **Writer** — Streams a polished briefing document using adaptive thinking

## Key Concepts

- **Agent specialization** — Each agent has a focused system prompt and capability set
- **Inter-agent context passing** — Researcher's notes feed into Analyst, whose structured output feeds into Writer
- **Pattern composition** — Combines tool use (Pattern 1), structured outputs (Pattern 2), streaming, and adaptive thinking
- **Streaming output** — Writer uses `client.messages.stream()` for real-time token display
- **Adaptive thinking** — Writer uses `thinking={"type": "adaptive"}` for deeper reasoning

## Pipeline

```
User Topic
    │
    ▼
┌──────────┐    notes     ┌──────────┐   analysis   ┌──────────┐
│Researcher├─────────────►│ Analyst  ├──────────────►│  Writer  │
│(tools)   │              │(struct)  │               │(stream)  │
└──────────┘              └──────────┘               └────┬─────┘
                                                          │
                                                          ▼
                                                  Executive Briefing
```

## Run It

```bash
python -m 03_multi_agent_orchestrator.main
```
