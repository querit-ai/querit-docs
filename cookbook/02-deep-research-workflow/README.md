# 02 · Deep Research 深度调研工作流（Search + Contents）

把「先广度找信源，再深度读原文」做成两阶段流水线：先用 `POST /v1/search`（`type: "deep"`）找出候选高权威链接，再把前 5 个 URL 交给 `POST /v1/contents` 批量抽 Markdown 正文，检查每页 `statuses` 后交给模型综合输出带引用的结构化简报。

## 为什么拆分 Search 和 Contents？

- **更省成本、更快**：不是所有搜索结果都值得抓全文。先看标题/摘要筛掉低质页，只对 Top N 核心页调 Contents。
- **状态可观测**：`POST /v1/contents` 会逐页返回 `statuses`，某个站点防爬或超时不影响其余页面入库。

## 快速运行

```bash
export QUERIT_API_KEY="qr-..."
export OPENAI_API_KEY="sk-..."

python main.py "Compare NVDA vs AMD data center GPU revenue growth in 2025-2026"
node main.mjs "Compare NVDA vs AMD data center GPU revenue growth in 2025-2026"
```
