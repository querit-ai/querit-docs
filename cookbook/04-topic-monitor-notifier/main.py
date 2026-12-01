"""Create and poll a Querit Monitor, forwarding only deduplicated new results to a webhook."""

import os
import sys

import httpx

API_BASE = "https://api.querit.ai"


def headers() -> dict[str, str]:
    return {
        "Authorization": f"Bearer {os.environ['QUERIT_API_KEY']}",
        "Content-Type": "application/json",
    }


def create_and_trigger(name: str, query: str, site: str | None = None) -> str:
    search_cfg: dict = {"query": query, "count": 10}
    if site:
        search_cfg["filters"] = {"sites": {"include": [site]}}

    resp = httpx.post(
        f"{API_BASE}/v1/monitors",
        headers=headers(),
        json={
            "name": name,
            "schedule": {"type": "interval", "period": "6h"},
            "search": search_cfg,
        },
        timeout=30.0,
    )
    resp.raise_for_status()
    monitor_id = resp.json()["data"]["monitor_id"]
    print(f"Created monitor: {monitor_id}")

    trig = httpx.post(f"{API_BASE}/v1/monitors/{monitor_id}/trigger", headers=headers(), timeout=30.0)
    trig.raise_for_status()
    print("Triggered initial execution:", trig.json().get("data"))
    return monitor_id


def poll_recent_and_notify(monitor_id: str) -> None:
    resp = httpx.get(
        f"{API_BASE}/v1/monitors/{monitor_id}/executions/recent",
        headers=headers(),
        params={"limit": 3},
        timeout=30.0,
    )
    resp.raise_for_status()
    items = resp.json().get("data", {}).get("items", [])

    new_links = []
    for entry in items:
        for ev in entry.get("events", []):
            payload = ev.get("payload", {})
            if payload.get("url"):
                new_links.append(f"- {payload.get('title', 'Untitled')}\n  {payload['url']}")

    if not new_links:
        print("No new pages found in recent executions.")
        return

    text = f"Querit Monitor `{monitor_id}` found {len(new_links)} new page(s):\n" + "\n".join(new_links)
    webhook = os.environ.get("WEBHOOK_URL")
    if webhook:
        httpx.post(webhook, json={"text": text}, timeout=15.0).raise_for_status()
        print("Delivered notification to webhook.")
    else:
        print(text)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "help"
    if cmd == "create" and len(sys.argv) >= 4:
        create_and_trigger(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    elif cmd == "poll" and len(sys.argv) >= 3:
        poll_recent_and_notify(sys.argv[2])
    else:
        print("Usage:\n  python main.py create <name> <query> [site]\n  python main.py poll <monitor_id>")
