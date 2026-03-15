"""Notification routing engine."""

from __future__ import annotations

from typing import Any, Callable

from .notifier import Notifier


class NotificationRouter:
    """Route notifications to channels based on configurable rules."""

    def __init__(self, notifier: Notifier) -> None:
        self._notifier = notifier
        self._rules: list[dict[str, Any]] = []
        self._severity_map: dict[str, list[str]] = {}
        self._type_map: dict[str, list[str]] = {}

    def add_rule(self, predicate: Callable[..., bool], channels: list[str], name: str = "") -> None:
        """Add a custom routing rule.

        The predicate receives (message, **kwargs) and returns True if the
        notification should be routed to the specified channels.
        """
        self._rules.append({
            "name": name or f"rule_{len(self._rules)}",
            "predicate": predicate,
            "channels": channels,
        })

    def by_severity(self, severity: str, channels: list[str]) -> None:
        """Map a severity level to one or more channels."""
        self._severity_map[severity] = channels

    def by_type(self, notification_type: str, channels: list[str]) -> None:
        """Map a notification type to one or more channels."""
        self._type_map[notification_type] = channels

    def route(self, message: str, **kwargs: Any) -> dict[str, Any]:
        """Route a notification to the appropriate channels based on rules."""
        target_channels: set[str] = set()

        # Check severity mapping
        severity = kwargs.get("severity")
        if severity and severity in self._severity_map:
            target_channels.update(self._severity_map[severity])

        # Check type mapping
        ntype = kwargs.get("type")
        if ntype and ntype in self._type_map:
            target_channels.update(self._type_map[ntype])

        # Check custom rules
        for rule in self._rules:
            try:
                if rule["predicate"](message, **kwargs):
                    target_channels.update(rule["channels"])
            except Exception:
                continue

        if not target_channels:
            return {"status": "no_match", "message": message}

        results: dict[str, list[dict[str, Any]]] = {"success": [], "failed": []}
        for channel in target_channels:
            try:
                result = self._notifier.send(channel, message, **kwargs)
                results["success"].append({"channel": channel, "result": result})
            except Exception as exc:
                results["failed"].append({"channel": channel, "error": str(exc)})

        return {"status": "routed", "results": results}
