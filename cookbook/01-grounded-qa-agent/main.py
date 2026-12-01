"""Grounded Q&A Agent using Querit Search API + OpenAI-compatible Tool Calling."""

import json
import os
import sys
from typing import Any

import httpx
from openai import OpenAI

QUERIT_URL = "https://api.querit.ai/v1/search"

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the live web with Querit and return cited highlights.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Focused search query."},
                    "count": {"type": "integer", "minimum": 1, "maximum": 10, "default": 5},
                    "time_range": {
                        "type": "string",
                        "description": "Optional relative window like d7, m1, y1.",
                    },
                },
                "required": ["query"],
            },
        },
    }
]


def querit_search(query: str, count: int = 5, time_range: str | None = None) -> list[dict[str, Any]]:
    payload: dict[str, Any] = {
        "query": query,
        "type": "pro",
        "count": count,
        "highlights": {"query": query, "maxCharacters": 400},
    }
    if time_range:
        payload["filters"] = {"timeRange": {"date": time_range}}

    resp = httpx.post(
        QUERIT_URL,
        headers={"Authorization": f"Bearer {os.environ['QUERIT_API_KEY']}"},
        json=payload,
        timeout=30.0,
    )
    resp.raise_for_status()
    items = resp.json().get("results", {}).get("result", [])
    return [
        {
            "title": item.get("title", ""),
            "url": item.get("url", ""),
            "published": item.get("page_age", ""),
            "excerpt": item.get("highlights") or item.get("snippet", ""),
        }
        for item in items
    ]


def ask_agent(question: str) -> str:
    client = OpenAI(
        api_key=os.environ["OPENAI_API_KEY"],
        base_url=os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1"),
    )
    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")

    messages: list[dict[str, Any]] = [
        {
            "role": "system",
            "content": (
                "You are a factual assistant. Use web_search to verify up-to-date facts. "
                "Cite every factual claim inline as [1], [2] and list full URLs at the end."
            ),
        },
        {"role": "user", "content": question},
    ]

    for _ in range(4):
        completion = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )
        msg = completion.choices[0].message
        if not msg.tool_calls:
            return msg.content or ""

        messages.append(msg.model_dump(exclude_none=True))
        for call in msg.tool_calls:
            args = json.loads(call.function.arguments)
            results = querit_search(**args)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": json.dumps(results, ensure_ascii=False),
                }
            )

    return "Reached maximum tool iterations without a final answer."


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "What changed in Python 3.13 regarding the GIL?"
    print(ask_agent(q))
