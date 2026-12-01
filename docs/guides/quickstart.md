# Quickstart

三分钟跑通第一次 Querit 实时搜索调用。

## 1. 获取并配置 API Key

前往 [Querit Dashboard](https://www.querit.ai/en/dashboard/home) 创建 API Key（每月 1,000 次免费搜索，免绑卡），然后配置环境变量：

```bash
export QUERIT_API_KEY="qr-your-api-key"
```

## 2. 发起第一次搜索

```bash
curl -sS -X POST "https://api.querit.ai/v1/search" \
  -H "Authorization: Bearer $QUERIT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Model Context Protocol Streamable HTTP specification", "count": 3}'
```

## 3. 读取结果

响应里 `error_code === 200` 表示成功，网页列表位于 `results.result`：

```json
{
  "error_code": 200,
  "error_msg": "",
  "search_id": 884210,
  "took": "185ms",
  "results": {
    "result": [
      {
        "title": "Transports - Model Context Protocol",
        "url": "https://modelcontextprotocol.io/specification/2025-03-26/basic/transports",
        "snippet": "Streamable HTTP replaces the legacy HTTP+SSE transport..."
      }
    ]
  }
}
```
