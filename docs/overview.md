# Querit API Overview

Querit 提供面向 AI 应用与 Agent 的实时网页检索、正文提取和持续监控 HTTP 接口。

- **Base URL**: `https://api.querit.ai`
- **Authentication**: `Authorization: Bearer <QUERIT_API_KEY>`
- **Content-Type**: `application/json`
- **OpenAPI 3.1.0**: [YAML](https://raw.githubusercontent.com/querit-ai/querit-docs/main/openapi/querit-openapi.yaml) | [JSON](https://raw.githubusercontent.com/querit-ai/querit-docs/main/openapi/querit-openapi.json)

## 核心接口一览

| 能力 | 接口 | 用途 |
| --- | --- | --- |
| Search | `POST /v1/search` | 实时搜索网页，支持垂直领域（代码/金融）、站点/时间/语言筛选、原文片段 `highlights` 和正文提取 |
| Contents | `POST /v1/contents` | 提交 1-10 个已知 URL，批量提取 Markdown、纯文本或 HTML 正文，返回逐页抓取状态 |
| Monitors | `/v1/monitors/*` (11 个接口) | 保存搜索条件按周期定时运行，自动与历史去重，仅返回新发现的网页事件 |

## 通用响应字段

所有接口都会返回以下顶层字段用于判定成功和排查问题：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `error_code` | `integer` | 请求级状态码，`200` 表示成功 |
| `error_msg` | `string` | 错误信息；成功时为空字符串 |
| `search_id` | `integer` | 本次请求的唯一追踪 ID；联系支持排查时请附上 |
