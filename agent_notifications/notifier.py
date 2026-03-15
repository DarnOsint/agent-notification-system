"""Core Notifier class for multi-channel notification delivery."""

from __future__ import annotations

import asyncio
from datetime import datetime, timezone
from typing import Any, Protocol

import httpx

from .history import NotificationHistory


class Channel(Protocol):
    """Protocol that all notification channels must implement."""

    def send(self, message: str, **kwargs: Any) -> dict[str, Any]: ...


class Notifier:
    """Central notification dispatcher supporting multiple channels."""

    def __init__(self) -> None:
        self._channels: dict[str, Channel] = {}
        self.history = NotificationHistory()

    def add_channel(self, name: str, channel: Channel) -> None:
        """Register a named channel."""
        self._channels[name] = channel

    def remove_channel(self, name: str) -> None:
        """Remove a registered channel."""
        self._channels.pop(name, None)

    def send(self, channel_name: str, message: str, **kwargs: Any) -> dict[str, Any]:
        """Send a notification through a specific channel."""
        if channel_name not in self._channels:
            raise ValueError(f"Unknown channel: {channel_name}")

        channel = self._channels[channel_name]
        result = channel.send(message, **kwargs)

        self.history.record(
            channel=channel_name,
            message=message,
            status=result.get("status", "sent"),
            metadata=kwargs,
        )
        return result

    async def send_async(self, channel_name: str, message: str, **kwargs: Any) -> dict[str, Any]:
        """Send a notification asynchronously."""
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(None, lambda: self.send(channel_name, message, **kwargs))
        return result

    def broadcast(self, message: str, **kwargs: Any) -> dict[str, list[dict[str, Any]]]:
        """Send a notification to all registered channels."""
        results: dict[str, list[dict[str, Any]]] = {"success": [], "failed": []}
        for name in self._channels:
            try:
                result = self.send(name, message, **kwargs)
                results["success"].append({"channel": name, "result": result})
            except Exception as exc:
                results["failed"].append({"channel": name, "error": str(exc)})
        return results

    def get_status(self) -> dict[str, Any]:
        """Return the current status of all channels and history stats."""
        return {
            "channels": list(self._channels.keys()),
            "channel_count": len(self._channels),
            "history_stats": self.history.stats(),
        }
