"""Console notification channel for local/debug output."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


class ConsoleChannel:
    """Print notifications to the console (stdout)."""

    def __init__(self, prefix: str = "[NOTIFY]", color: bool = True) -> None:
        self._prefix = prefix
        self._color = color
        self._severity_colors = {
            "info": "\033[94m",
            "warning": "\033[93m",
            "error": "\033[91m",
            "critical": "\033[95m",
        }
        self._reset = "\033[0m"

    def format_output(self, message: str, **kwargs: Any) -> str:
        """Format a notification message for console display."""
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        severity = kwargs.get("severity", "info")
        formatted = f"{self._prefix} [{timestamp}] [{severity.upper()}] {message}"

        if self._color and severity in self._severity_colors:
            formatted = f"{self._severity_colors[severity]}{formatted}{self._reset}"

        return formatted

    def send(self, message: str, **kwargs: Any) -> dict[str, Any]:
        """Print a notification to the console."""
        output = self.format_output(message, **kwargs)
        print(output)
        return {"status": "sent", "output": output}
