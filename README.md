# Querit API Docs, OpenAPI & Cookbook

Official developer resources for the [Querit API](https://www.querit.ai) — real-time web search, content extraction, and topic monitoring built for AI applications and agents.

## Direct Resource URLs

Paste these raw URLs directly into Postman, Apifox, Insomnia, Cursor, Claude Code, or OpenAPI code generators:

| Resource | Raw URL | Purpose |
| --- | --- | --- |
| **OpenAPI 3.1 (YAML)** | `https://raw.githubusercontent.com/querit-ai/querit-docs/main/openapi/querit-openapi.yaml` | Latest HTTP API schema (recommended for codegen & API clients) |
| **OpenAPI 3.1 (JSON)** | `https://raw.githubusercontent.com/querit-ai/querit-docs/main/openapi/querit-openapi.json` | Latest HTTP API schema in JSON |
| **`llms.txt`** | `https://raw.githubusercontent.com/querit-ai/querit-docs/main/llms.txt` | Markdown documentation index for AI assistants and agents |
| **`llms-full.txt`** | `https://raw.githubusercontent.com/querit-ai/querit-docs/main/llms-full.txt` | Single-file Markdown API reference |

## Repository Layout

```text
querit-docs/
├── llms.txt                 # Markdown documentation index
├── llms-full.txt            # Single-file Markdown API reference
├── openapi/
│   ├── querit-openapi.yaml  # Latest OpenAPI 3.1.0 spec (stable URL)
│   ├── querit-openapi.json
│   └── versions/            # Dated spec snapshots
├── docs/                    # Clean standalone Markdown pages (Auth, Search, Contents, Monitors, Errors)
└── cookbook/                # Runnable Python & Node.js 20+ recipes for AI agents
```

## Quick API Test

Get a free API key (1,000 searches/month, no credit card) at [Querit Dashboard](https://www.querit.ai/en/dashboard/home):

```bash
export QUERIT_API_KEY="qr-your-api-key"

curl -sS -X POST "https://api.querit.ai/v1/search" \
  -H "Authorization: Bearer $QUERIT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Model Context Protocol Streamable HTTP", "count": 3, "highlights": true}'
```

## Cookbook Recipes

- [01 · Grounded Q&A Agent](./cookbook/01-grounded-qa-agent/) — OpenAI / DeepSeek / Qwen tool calling + `POST /v1/search` inline citations
- [02 · Deep Research Workflow](./cookbook/02-deep-research-workflow/) — Two-stage `Search (deep)` -> `Contents (markdown)` research brief
- [03 · Coding Docs Verifier](./cookbook/03-coding-docs-verifier/) — Official doc verification with `filters.vertical: "code"`
- [04 · Topic Monitor Notifier](./cookbook/04-topic-monitor-notifier/) — Deduplicated incremental alerts with Monitors + Webhook

## Related Repositories

- [`querit-ai/querit-python`](https://github.com/querit-ai/querit-python) — Official Python SDK
- [`querit-ai/querit-mcp`](https://github.com/querit-ai/querit-mcp) — Hosted MCP server
- [`querit-ai/querit-plugins`](https://github.com/querit-ai/querit-plugins) — Plugins for Claude Code, OpenCode, Pi, DeepSeek Harness, n8n, Zapier
- [`querit-ai/querit_cli`](https://github.com/querit-ai/querit_cli) — Terminal CLI
