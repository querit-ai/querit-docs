# 01 · 联网问答 Agent（Tool Calling + 引用溯源）

让大模型自己决定什么时候搜索、搜什么关键词，通过 `POST /v1/search` 配合 `highlights` 拉取高信噪比原文片段，最终回答自动附带 `[1]` 编号与来源链接。

## 运行流程

```text
User Question
   │
   ▼
LLM (with web_search tool) ──► decides 1..N search queries
   │
   ▼
POST /v1/search (highlights: true) ──► returns ranked snippets + highlights
   │
   ▼
LLM synthesizes grounded answer with inline [1][2] citations
```

## 快速运行

```bash
export QUERIT_API_KEY="qr-..."
export OPENAI_API_KEY="sk-..."
export OPENAI_BASE_URL="https://api.openai.com/v1"   # 可换 DeepSeek / Qwen 网关
export OPENAI_MODEL="gpt-4o-mini"

# Python (pip install openai httpx)
python main.py "What changed in Python 3.13 regarding the GIL?"

# Node.js 20+ (零依赖，直接运行)
node main.mjs "What changed in Python 3.13 regarding the GIL?"
```
