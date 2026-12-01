# Authentication

所有 Querit HTTP 接口使用同一种 Bearer Token 鉴权方式。

## 请求头写法

```http
Authorization: Bearer <QUERIT_API_KEY>
Content-Type: application/json
```

在 [Querit Dashboard](https://www.querit.ai/en/dashboard/home) 创建并复制 API Key（免费账户含每月 1,000 次免费搜索额度，无需绑定信用卡）。

## 推荐的环境变量配置

不要把 API Key 硬编码在仓库或前端公开代码里，统一通过服务端环境变量注入：

```bash
export QUERIT_API_KEY="qr-your-api-key"
```

```bash
curl -sS -X POST "https://api.querit.ai/v1/search" \
  -H "Authorization: Bearer $QUERIT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Python 3.13 free-threaded mode status", "count": 3}'
```

## 常见鉴权与权限报错

| HTTP 状态码 | 常见原因 | 排查建议 |
| --- | --- | --- |
| `401 Unauthorized` | 缺少 `Authorization` 头、忘记加 `Bearer ` 前缀，或 Key 已失效 | 检查请求头是否为 `Authorization: Bearer <API_KEY>`，并在 Dashboard 确认 Key 状态 |
| `403 Forbidden` (Contents) | 账户未开通 Contents 订阅，或预付额度已用尽 | 每月免费 Search 次数不抵扣 Contents，请在 Dashboard 检查 Contents 额度 |
| `403 Forbidden` (Monitors) | 账户启用了零数据留存（ZDR） | ZDR 模式下服务端不持久化任何查询，无法使用定时监控接口 |
| `429 Too Many Requests` | 超过当前套餐 QPS 限流 | Free 为 1 req/s、标准 PAYG 为 10 req/s；请做指数退避重试 |
