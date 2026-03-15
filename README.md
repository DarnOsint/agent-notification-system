## 💖 Support This Project — Donations Keep It Free!

If you find this project useful, please consider donating to help keep it free and maintained.

**BTC:** `bc1pzwa89e05x3ym25729tdduc0t77ktpe2xf24mwlw6ryamx3dz6v9q478eul`

**SOL:** `DScse4Skd1JpW3sc7RrdMeJdZVkUpXw6X98B28Uv9Gmp`

---

# Agent Notification System

A multi-channel notification system for AI agents — email, Slack, webhooks, and SMS alerts.

## Features

- **Multi-channel delivery** — Email, Slack, Webhook, and Console channels out of the box
- **Smart routing** — Route notifications by severity, type, or custom rules
- **Template engine** — Register and render reusable notification templates
- **Notification history** — Track, query, and get stats on all sent notifications
- **Async support** — Send notifications asynchronously with `httpx`
- **Broadcast** — Send a single notification to all configured channels at once
- **Retry logic** — Configurable retry for webhook delivery

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from agent_notifications import Notifier, ConsoleChannel

notifier = Notifier()
notifier.add_channel("console", ConsoleChannel())
notifier.send("console", "Hello from your AI agent!", severity="info")
```

## Multi-Channel Example

```python
from agent_notifications import Notifier, ConsoleChannel, SlackChannel, WebhookChannel

notifier = Notifier()
notifier.add_channel("console", ConsoleChannel())
notifier.add_channel("slack", SlackChannel(webhook_url="https://hooks.slack.com/..."))
notifier.add_channel("webhook", WebhookChannel(url="https://example.com/hook"))

# Broadcast to all channels
notifier.broadcast("System alert: anomaly detected", severity="critical")
```

## Routing

```python
from agent_notifications import NotificationRouter, Notifier, ConsoleChannel

notifier = Notifier()
notifier.add_channel("console", ConsoleChannel())

router = NotificationRouter(notifier)
router.by_severity("critical", ["console"])
router.route("Database connection lost", severity="critical")
```

## Templates

```python
from agent_notifications import TemplateManager

tm = TemplateManager()
tm.register("alert", "ALERT [{severity}]: {message}")
rendered = tm.render("alert", severity="critical", message="Disk full")
```

## Architecture

```
agent_notifications/
├── __init__.py          # Public API exports
├── notifier.py          # Core Notifier class
├── router.py            # Notification routing engine
├── templates.py         # Template manager
├── history.py           # Notification history tracker
└── channels/
    ├── __init__.py
    ├── email.py         # Email channel
    ├── slack.py         # Slack channel
    ├── webhook.py       # Webhook channel
    └── console.py       # Console channel
```

## License

MIT License — see [LICENSE](LICENSE) for details.
