"""Email notification channel."""

from __future__ import annotations

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Any


class EmailChannel:
    """Send notifications via email using SMTP."""

    def __init__(
        self,
        smtp_host: str = "localhost",
        smtp_port: int = 587,
        username: str | None = None,
        password: str | None = None,
        from_addr: str = "agent@localhost",
        to_addrs: list[str] | None = None,
        use_tls: bool = True,
    ) -> None:
        self._config = {
            "smtp_host": smtp_host,
            "smtp_port": smtp_port,
            "username": username,
            "password": password,
            "from_addr": from_addr,
            "to_addrs": to_addrs or [],
            "use_tls": use_tls,
        }
        self._templates: dict[str, str] = {
            "default": "{message}",
        }

    def configure(self, **kwargs: Any) -> None:
        """Update email configuration."""
        self._config.update(kwargs)

    def template(self, name: str, body: str) -> None:
        """Register an email body template."""
        self._templates[name] = body

    def send(
        self,
        message: str,
        subject: str = "Agent Notification",
        to: list[str] | None = None,
        template: str = "default",
        **kwargs: Any,
    ) -> dict[str, Any]:
        """Send an email notification."""
        recipients = to or self._config["to_addrs"]
        if not recipients:
            return {"status": "error", "detail": "No recipients configured"}

        body_template = self._templates.get(template, "{message}")
        body = body_template.format(message=message, **kwargs)

        msg = MIMEMultipart()
        msg["From"] = self._config["from_addr"]
        msg["To"] = ", ".join(recipients)
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        try:
            with smtplib.SMTP(self._config["smtp_host"], self._config["smtp_port"]) as server:
                if self._config["use_tls"]:
                    server.starttls()
                if self._config["username"] and self._config["password"]:
                    server.login(self._config["username"], self._config["password"])
                server.sendmail(self._config["from_addr"], recipients, msg.as_string())
            return {"status": "sent", "recipients": recipients}
        except Exception as exc:
            return {"status": "error", "detail": str(exc)}
