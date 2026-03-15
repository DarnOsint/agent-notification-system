"""Slack notification channel."""

from __future__ import annotations

from typing import Any

import httpx


class SlackChannel:
    """Send notifications to Slack via incoming webhooks."""

    def __init__(self, webhook_url: str = "", timeout: float = 10.0) -> None:
        self._config = {
            "webhook_url": webhook_url,
            "timeout": timeout,
        }

    def configure(self, **kwargs: Any) -> None:
        """Update Slack configuration."""
        self._config.update(kwargs)

    def send(self, message: str, **kwargs: Any) -> dict[str, Any]:
        """Send a plain text message to Slack."""
        if not self._config["webhook_url"]:
            return {"status": "error", "detail": "No webhook URL configured"}

        payload: dict[str, Any] = {"text": message}
        channel = kwargs.get("channel")
        if channel:
            payload["channel"] = channel

        try:
            response = httpx.post(
                self._config["webhook_url"],
                json=payload,
                timeout=self._config["timeout"],
            )
            response.raise_for_status()
            return {"status": "sent", "status_code": response.status_code}
        except httpx.HTTPError as exc:
            return {"status": "error", "detail": str(exc)}

    def send_block(self, blocks: list[dict[str, Any]], text: str = "", **kwargs: Any) -> dict[str, Any]:
        """Send a Slack Block Kit message."""
        if not self._config["webhook_url"]:
            return {"status": "error", "detail": "No webhook URL configured"}

        payload: dict[str, Any] = {"blocks": blocks}
        if text:
            payload["text"] = text

        try:
            response = httpx.post(
                self._config["webhook_url"],
                json=payload,
                timeout=self._config["timeout"],
            )
            response.raise_for_status()
            return {"status": "sent", "status_code": response.status_code}
        except httpx.HTTPError as exc:
            return {"status": "error", "detail": str(exc)}
