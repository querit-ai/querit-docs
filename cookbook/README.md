# Querit Cookbook

面向 AI 应用与 Agent 开发者的 4 个实战配方。每个目录都包含可直接运行的 **Python** 和 **Node.js (20+)** 完整脚本。

| # | 实战场景 | 用到的接口 | 适用场景 |
| --- | --- | --- | --- |
| 01 | [联网问答 Agent (Tool Calling + Citations)](./01-grounded-qa-agent/) | `POST /v1/search` | 给任意 OpenAI / DeepSeek / Qwen 模型接上带溯源引用的实时搜索 |
| 02 | [Deep Research 深度调研工作流](./02-deep-research-workflow/) | `POST /v1/search` + `POST /v1/contents` | 先检索筛信源，再批量抽 Markdown 正文，输出结构化带引用研报 |
| 03 | [Coding Agent 代码与文档核查](./03-coding-docs-verifier/) | `POST /v1/search` (`vertical: code`) + `POST /v1/contents` | 查指定版本官方文档和源码，避免模型编造过期 API 参数 |
| 04 | [行业动态 / 论文增量监控机器人](./04-topic-monitor-notifier/) | `POST /v1/monitors` + `GET .../executions/recent` | 自动定时追踪主题新增网页，去重后推 Slack / 飞书 / 钉钉 Webhook |

## 通用环境变量

```bash
export QUERIT_API_KEY="qr-your-api-key"

# 01 / 02 / 03 中需要调用大模型时配置（兼容 OpenAI / DeepSeek / Qwen 等任意网关）
export OPENAI_API_KEY="sk-your-llm-key"
export OPENAI_BASE_URL="https://api.openai.com/v1"   # 例如 DeepSeek 用 https://api.deepseek.com/v1
export OPENAI_MODEL="gpt-4o-mini"                    # 例如 deepseek-chat
```
