"""Verify library API signatures against versioned official docs using Querit Code Search."""

import os
import sys

import httpx


def verify_api_docs(symbol_query: str, official_domain: str) -> None:
    headers = {
        "Authorization": f"Bearer {os.environ['QUERIT_API_KEY']}",
        "Content-Type": "application/json",
    }

    # Note: omit `rank` whenever filters.vertical == "code".
    search_resp = httpx.post(
        "https://api.querit.ai/v1/search",
        headers=headers,
        json={
            "query": symbol_query,
            "count": 5,
            "filters": {
                "vertical": "code",
                "sites": {"include": [official_domain]},
            },
            "highlights": {
                "query": f"Exact parameter signature and version added for {symbol_query}",
                "maxCharacters": 500,
            },
        },
        timeout=30.0,
    )
    search_resp.raise_for_status()
    hits = search_resp.json().get("results", {}).get("result", [])

    if not hits:
        print("No matching official documentation found.")
        return

    print(f"Found {len(hits)} official references on {official_domain}:\n")
    for idx, item in enumerate(hits, start=1):
        print(f"[{idx}] {item.get('title')}")
        print(f"    URL: {item.get('url')}")
        print(f"    Highlight: {item.get('highlights') or item.get('snippet', '')}\n")

    # Fetch the top hit's Markdown when full signature verification is needed.
    top_url = hits[0]["url"]
    content_resp = httpx.post(
        "https://api.querit.ai/v1/contents",
        headers=headers,
        json={"urls": [top_url], "markdown": True},
        timeout=45.0,
    )
    content_resp.raise_for_status()
    results = content_resp.json().get("results", [])
    if results and results[0].get("markdown"):
        print("--- Top Reference Markdown Excerpt ---")
        print(results[0]["markdown"][:1200])


if __name__ == "__main__":
    query = sys.argv[1] if len(sys.argv) > 1 else "Python 3.11 asyncio TaskGroup create_task eager_start"
    domain = sys.argv[2] if len(sys.argv) > 2 else "docs.python.org"
    verify_api_docs(query, domain)
