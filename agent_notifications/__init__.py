"""Agent Notification System — multi-channel notifications for AI agents."""

from .notifier import Notifier
from .router import NotificationRouter
from .templates import TemplateManager
from .history import NotificationHistory
from .channels.console import ConsoleChannel
from .channels.email import EmailChannel
from .channels.slack import SlackChannel
from .channels.webhook import WebhookChannel

__all__ = [
    "Notifier",
    "NotificationRouter",
    "TemplateManager",
    "NotificationHistory",
    "ConsoleChannel",
    "EmailChannel",
    "SlackChannel",
    "WebhookChannel",
]

__version__ = "0.1.0"
