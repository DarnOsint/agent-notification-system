"""Generic webhook notification channel."""

from __future__ import annotations

import time
from typing import Any

import httpx


class WebhookChannel:
    """Send notifications via HTTP webhooks with retry support."""

    def __init__(
        self,
        url: str = "",
        method: str = "POST",
        headers: dict[str, str] | None = None,
        timeout: float = 10.0,
        max_retries: int = 3,
        retry_delay: float = 1.0,
    ) -> None:
        self._config = {
            "url": url,
            "method": method,
            "headers": headers or {"Content-Type": "application/json"},
            "timeout": timeout,
            "max_retries": max_retries,
            "retry_delay": retry_delay,
        }

    def configure(self, **kwargs: Any) -> None:
        """Update webhook configuration."""
        self._config.update(kwargs)

    def send(self, message: str, **kwargs: Any) -> dict[str, Any]:
        """Send a notification payload to the configured webhook URL."""
        if not self._config["url"]:
            return {"status": "error", "detail": "No webhook URL configured"}

        payload = {"message": message, **kwargs}

        try:
            response = httpx.request(
                self._config["method"],
                self._config["url"],
                json=payload,
                headers=self._config["headers"],
                timeout=self._config["timeout"],
            )
            response.raise_for_status()
            return {"status": "sent", "status_code": response.status_code}
        except httpx.HTTPError as exc:
            return {"status": "error", "detail": str(exc)}

    def retry(self, message: str, **kwargs: Any) -> dict[str, Any]:
        """Send with automatic retries on failure."""
        last_error = None
        for attempt in range(1, self._config["max_retries"] + 1):
            result = self.send(message, **kwargs)
            if result["status"] == "sent":
                result["attempts"] = attempt
                return result
            last_error = result.get("detail", "Unknown error")
            if attempt < self._config["max_retries"]:
                time.sleep(self._config["retry_delay"])

        return {
            "status": "error",
            "detail": f"Failed after {self._config['max_retries']} attempts: {last_error}",
            "attempts": self._config["max_retries"],
        }
