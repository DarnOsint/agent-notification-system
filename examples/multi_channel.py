"""Example: multi-channel routing with templates."""

from agent_notifications import (
    Notifier,
    NotificationRouter,
    TemplateManager,
    ConsoleChannel,
    WebhookChannel,
)


def main() -> None:
    # --- Set up the notifier with multiple channels ---
    notifier = Notifier()
    notifier.add_channel("console", ConsoleChannel())
    notifier.add_channel("webhook", WebhookChannel(url="https://httpbin.org/post"))

    # --- Configure routing by severity ---
    router = NotificationRouter(notifier)
    router.by_severity("info", ["console"])
    router.by_severity("warning", ["console"])
    router.by_severity("error", ["console", "webhook"])
    router.by_severity("critical", ["console", "webhook"])

    # --- Register templates ---
    templates = TemplateManager()
    templates.register("alert", "[{severity}] {message}")
    templates.register("deploy", "Deploy {version} to {env}: {message}")

    # --- Route messages through the system ---
    print("=== Routing by severity ===\n")
    router.route("All systems operational.", severity="info")
    router.route("Latency is elevated.", severity="warning")
    router.route("Error rate exceeded threshold.", severity="error")

    # --- Use templates ---
    print("\n=== Using templates ===\n")
    rendered = templates.render("deploy", version="v2.4.1", env="production", message="success")
    notifier.send("console", rendered, severity="info")

    # --- Broadcast to all channels ---
    print("\n=== Broadcasting ===\n")
    results = notifier.broadcast("Scheduled maintenance in 15 minutes.", severity="warning")
    print(f"Broadcast results: {len(results['success'])} succeeded, {len(results['failed'])} failed")

    # --- Display stats ---
    print(f"\nHistory stats: {notifier.history.stats()}")


if __name__ == "__main__":
    main()
