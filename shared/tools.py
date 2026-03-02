"""Tool dispatch helpers for agentic loops."""

from __future__ import annotations
from typing import Any, Callable


class ToolRegistry:
    """Registry mapping tool names to handler functions."""

    def __init__(self):
        self._handlers: dict[str, Callable] = {}
        self._definitions: list[dict] = []

    def register(
        self,
        name: str,
        description: str,
        input_schema: dict,
        handler: Callable[..., Any],
    ):
        """Register a tool with its definition and handler."""
        self._handlers[name] = handler
        self._definitions.append({
            "name": name,
            "description": description,
            "input_schema": input_schema,
        })

    @property
    def definitions(self) -> list[dict]:
        """Return tool definitions for the API."""
        return self._definitions

    def dispatch(self, name: str, input_data: dict) -> str:
        """Execute a tool by name and return string result."""
        handler = self._handlers.get(name)
        if not handler:
            return f"Error: Unknown tool '{name}'"
        try:
            result = handler(**input_data)
            return str(result)
        except Exception as e:
            return f"Error executing {name}: {e}"
