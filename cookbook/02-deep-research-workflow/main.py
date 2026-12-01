"""Two-stage Deep Research pipeline: Querit Search (deep) -> Querit Contents -> Cited Brief."""

import os
import sys
from typing import Any

import httpx
from openai import OpenAI

API_BASE = "https://api.querit.ai"


def headers() -> dict[str, str]:
    return {
        "Authorization": f"Bearer {os.environ['QUERIT_API_KEY']}",
        "Content-Type": "application/json",
    }


def discover_sources(topic: str, count: int = 8) -> list[dict[str, Any]]:
    resp = httpx.post(
        f"{API_BASE}/v1/search",
        headers=headers(),
        json={
            "query": topic,
            "type": "deep",
            "count": count,
            "filters": {"timeRange": {"date": "y1"}},
        },
        timeout=45.0,
    )
    resp.raise_for_status()
    return resp.json().get("results", {}).get("result", [])


def fetch_markdown_pages(urls: list[str], max_chars: int = 6000) -> list[dict[str, str]]:
    resp = httpx.post(
        f"{API_BASE}/v1/contents",
        headers=headers(),
        json={"urls": urls[:10], "markdown": True, "text": False},
        timeout=60.0,
    )
    resp.raise_for_status()
    data = resp.json()

    ok_ids = {s["id"] for s in data.get("statuses", []) if s.get("status") == "success"}
    pages = []
    for item in data.get("results", []):
        if item.get("id") in ok_ids and item.get("markdown"):
            pages.append(
                {
                    "title": item.get("title") or item.get("url", ""),
                    "url": item.get("url", ""),
                    "markdown": item["markdown"][:max_chars],
                }
            )
    return pages


def synthesize_brief(topic: str, pages: list[dict[str, str]]) -> str:
    context = "\n\n".join(
        f"### Source [{idx}] {p['title']}\nURL: {p['url']}\n\n{p['markdown']}"
        for idx, p in enumerate(pages, start=1)
    )
    client = OpenAI(
        api_key=os.environ["OPENAI_API_KEY"],
        base_url=os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1"),
    )
    completion = client.chat.completions.create(
        model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
        messages=[
            {
                "role": "system",
                "content": (
                    "Write a concise, evidence-backed research brief using ONLY the provided sources. "
                    "Use inline citations like [1], highlight conflicting numbers if any, and end with a Sources section."
                ),
            },
            {"role": "user", "content": f"Topic: {topic}\n\n{context}"},
        ],
    )
    return completion.choices[0].message.content or ""


if __name__ == "__main__":
    topic = " ".join(sys.argv[1:]) or "Compare NVDA vs AMD data center GPU revenue growth"
    hits = discover_sources(topic, count=6)
    urls = [h["url"] for h in hits if h.get("url")][:5]
    pages = fetch_markdown_pages(urls)
    if not pages:
        raise SystemExit("No readable pages extracted from Contents API.")
    print(synthesize_brief(topic, pages))
