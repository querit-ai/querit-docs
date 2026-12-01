# Pricing & Rate Limits

| 套餐 | Search QPS 上限 | 单次最大 `count` | 站点筛选上限 | 备注 |
| --- | --- | --- | --- | --- |
| Free | 1 req/s | 10 条 | include/exclude 各 1 个 | 每月 1,000 次免费搜索；不抵扣 Contents |
| Standard PAYG | 10 req/s | 20 条 | 合计最多 20 个 | 按量计费，支持开通 Contents 与 Monitors |
| Enterprise | 按合同约定 | 最高 100 条 | 合计最多 20 个 | 支持 AWS Marketplace 采购、ZDR 与专属 SLA |

## 重试建议

- 仅对 `429`、`500`、`502`、`503`、`504` 和网络超时做指数退避重试（如 `0.5s -> 1s -> 2s` 加随机抖动）。
- 不要重试 `400`、`401`、`403`、`404`。
