"""Notification history tracker."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


class NotificationHistory:
    """Record and query notification history."""

    def __init__(self) -> None:
        self._records: list[dict[str, Any]] = []

    def record(
        self,
        channel: str,
        message: str,
        status: str = "sent",
        metadata: dict[str, Any] | None = None,
    ) -> None:
        """Record a sent notification."""
        self._records.append({
            "channel": channel,
            "message": message,
            "status": status,
            "metadata": metadata or {},
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

    def get_recent(self, limit: int = 10) -> list[dict[str, Any]]:
        """Return the most recent notifications."""
        return list(reversed(self._records[-limit:]))

    def get_by_channel(self, channel: str) -> list[dict[str, Any]]:
        """Return all notifications for a specific channel."""
        return [r for r in self._records if r["channel"] == channel]

    def stats(self) -> dict[str, Any]:
        """Return aggregate statistics about notification history."""
        total = len(self._records)
        by_channel: dict[str, int] = {}
        by_status: dict[str, int] = {}

        for r in self._records:
            by_channel[r["channel"]] = by_channel.get(r["channel"], 0) + 1
            by_status[r["status"]] = by_status.get(r["status"], 0) + 1

        return {
            "total": total,
            "by_channel": by_channel,
            "by_status": by_status,
        }
