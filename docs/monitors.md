# Monitors API (`/v1/monitors/*`)

把搜索条件保存为定时监控任务。Querit 按设定周期自动执行搜索并与历史去重，只有新发现的网页会生成增量事件。

- **Auth**: `Authorization: Bearer <QUERIT_API_KEY>`
- **ZDR 限制**: 已启用零数据留存（ZDR）的账户调用任何 Monitors 接口都会返回 HTTP 403。
- **计费说明**: 每次定时执行或手动 `trigger` 计一次搜索。

## 三步接入流程

1. 先用 `POST /v1/search` 验证查询和筛选条件能找到目标网页。
2. 调用 `POST /v1/monitors` 创建监控任务，保存 `data.monitor_id`；如需立刻测试可调用 `POST /v1/monitors/{monitor_id}/trigger`。
3. 轮询 `GET /v1/monitors/{monitor_id}/executions/recent`，检查每轮的 `new_results` 并从事件 `payload` 消费新增网页。

## 全部 11 个接口速查

| 分组 | 方法 | 路径 | 说明 |
| --- | --- | --- | --- |
| 任务管理 | `POST` | `/v1/monitors` | 创建监控：保存查询和执行周期。创建成功后，服务会在下一个计划时间执行搜索。 |
| 任务管理 | `POST` | `/v1/monitors/{monitor_id}` | 更新监控：修改名称、周期或搜索配置，至少提交一项。 |
| 任务管理 | `POST` | `/v1/monitors/{monitor_id}/pause` | 暂停监控：暂停后续的计划执行。 |
| 任务管理 | `POST` | `/v1/monitors/{monitor_id}/resume` | 恢复监控：让已暂停的监控重新按计划执行。 |
| 任务管理 | `GET` | `/v1/monitors` | 列出监控：按名称或状态查找监控任务，分页返回任务概要。 |
| 任务管理 | `GET` | `/v1/monitors/{monitor_id}` | 查看监控：查看指定监控的完整配置，包括创建时保存的查询。 |
| 任务管理 | `DELETE` | `/v1/monitors/{monitor_id}` | 删除监控：删除指定的监控任务。 |
| 执行与结果 | `POST` | `/v1/monitors/{monitor_id}/trigger` | 立即执行：手动发起一次执行，获得本轮执行标识和新增结果数。 |
| 执行与结果 | `GET` | `/v1/monitors/{monitor_id}/executions/recent` | 读取最近结果：按时间倒序返回最近几次执行及各轮新增事件。 |
| 执行与结果 | `GET` | `/v1/monitors/{monitor_id}/executions` | 列出执行记录：分页查看任务的执行历史、状态和耗时。 |
| 执行与结果 | `GET` | `/v1/monitors/{monitor_id}/executions/{execution_id}` | 查看单次执行：用任务标识和执行标识定位单次执行，查看这一轮的状态和事件。 |

## 创建监控核心参数 (`POST /v1/monitors`)

| 参数 | 类型 | 必填/默认 | 说明 |
| --- | --- | --- | --- |
| `name` | `string` | 必填 | 监控任务的名称。 |
| `schedule` | `object` | 必填 | 监控任务的执行周期。 |
| `schedule.type` | `string` | 必填 | 监控的调度方式。 可选值：`interval`。 |
| `schedule.period` | `string` | 必填 | 两次计划执行之间的间隔。 共 26 个可选值（如 `1h`、`2h`、`3h`、`4h`、`5h` 等，完整枚举见 OpenAPI）。 |
| `search` | `object` | 必填 | 监控任务每次执行时使用的 Search 请求体。 |
| `search.query` | `string` | 必填 | 任务每次执行时使用的查询。至少包含一个非空白字符。 |
| `search.count` | `integer` | 可选 (默认 `10`) | 每轮请求的结果条数；执行时受当前套餐上限约束。 |
| `search.needContent` | `boolean` | 可选 (默认 `false`) | 是否在本轮搜索中请求网页正文。 |


## 读取最近增量结果 (`GET /v1/monitors/{monitor_id}/executions/recent`)

| 参数 | 类型 | 必填/默认 | 说明 |
| --- | --- | --- | --- |
| `monitor_id` | `string · path` | 必填 | 目标监控任务的标识，取自创建响应的 data.monitor_id。 限制：32 位十六进制字符串 |
| `limit` | `integer · query` | 可选 (默认 `10`) | 返回最近几次执行及其新增事件。 |


## 创建并立即触发示例

```bash
# 1. 创建每 6 小时运行一次的监控任务
curl -sS -X POST "https://api.querit.ai/v1/monitors" \
  -H "Authorization: Bearer $QUERIT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "arXiv Agent Search Papers",
    "schedule": { "type": "interval", "period": "6h" },
    "search": {
      "query": "LLM agent web search grounding benchmark",
      "count": 10,
      "filters": {
        "sites": { "include": ["arxiv.org"] },
        "timeRange": { "date": "d7" }
      }
    }
  }'

# 2. 读取最近一次执行的增量结果
curl -sS "https://api.querit.ai/v1/monitors/<MONITOR_ID>/executions/recent?limit=5" \
  -H "Authorization: Bearer $QUERIT_API_KEY"
```
