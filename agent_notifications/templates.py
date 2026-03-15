"""Template manager for reusable notification formats."""

from __future__ import annotations

from typing import Any


class TemplateManager:
    """Register, list, and render notification templates."""

    def __init__(self) -> None:
        self._templates: dict[str, str] = {}

    def register(self, name: str, template: str) -> None:
        """Register a named template string.

        Templates use Python str.format() syntax, e.g.:
            "ALERT [{severity}]: {message}"
        """
        self._templates[name] = template

    def render(self, name: str, **kwargs: Any) -> str:
        """Render a registered template with the provided variables."""
        if name not in self._templates:
            raise KeyError(f"Template not found: {name}")
        return self._templates[name].format(**kwargs)

    def list_templates(self) -> list[str]:
        """Return a list of all registered template names."""
        return list(self._templates.keys())
