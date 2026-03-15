"""Basic example: send a notification through the console channel."""

from agent_notifications import Notifier, ConsoleChannel

def main() -> None:
    # Create a notifier and register the console channel
    notifier = Notifier()
    notifier.add_channel("console", ConsoleChannel())

    # Send notifications at different severity levels
    notifier.send("console", "System started successfully.", severity="info")
    notifier.send("console", "Memory usage above 80%.", severity="warning")
    notifier.send("console", "Failed to connect to database.", severity="error")
    notifier.send("console", "Service is unresponsive — restarting.", severity="critical")

    # Check notifier status
    status = notifier.get_status()
    print(f"\nNotifier status: {status}")

    # View recent history
    recent = notifier.history.get_recent(limit=5)
    print(f"\nRecent notifications ({len(recent)}):")
    for entry in recent:
        print(f"  [{entry['channel']}] {entry['message']}")


if __name__ == "__main__":
    main()
