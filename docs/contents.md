# Contents API (`POST /v1/contents`)

提交 1 至 10 个已知 URL，批量提取网页的纯文本、Markdown 或 HTML 正文，并逐页返回抓取状态。适合接在 `POST /v1/search` 之后，只对筛选出的高价值网页读取完整正文。

- **Endpoint**: `POST https://api.querit.ai/v1/contents`
- **Auth**: `Authorization: Bearer <QUERIT_API_KEY>`
- **权限提示**: 需有效的 Contents 订阅或预付额度；每月免费 Search 次数不抵扣 Contents，未开通时返回 HTTP 403。

## 请求参数

| 参数 | 类型 | 必填/默认 | 说明 |
| --- | --- | --- | --- |
| `urls` | `string[]` | 必填 | 待提取正文的网页地址列表。 限制：每次 1–10 个 URL |
| `format` | `string` | 可选 (默认 `markdown`) | 指定 results[].content 中网页正文的格式。 可选值：`text`、`markdown`、`html`。 |
| `crawlTimeout` | `integer` | 可选 (默认 `10`) | 抓取单个网页的超时时间，单位为秒。 限制：1–60 秒 |
| `contentMaxChars` | `integer | null` | 可选 (默认 `可用全文`) | 每个 URL 返回的正文字符上限，按 Unicode 码点计数。 限制：1–1,000,000 个 Unicode 码点。仅接受整数或 null；0、小数、数字字符串及超上限值均无效。 |
| `highlights` | `object` | 可选 | 指定如何从每个网页中提取与问题相关的原文片段。 |
| `highlights.query` | `string` | 可选 | 用于选择相关片段的查询。 |
| `highlights.maxCharacters` | `integer` | 可选 (默认 `由模型选择`) | 每个 URL 返回的所有相关片段的字符总上限。 限制：100–8000 |
| `extrasMeta` | `boolean` | 可选 (默认 `false`) | 是否返回额外的页面元数据。 |


## 响应字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `results[]` | `object[]` | 成功提取的网页及其内容。 |
| `results[].id` | `string` | 页面抓取标识，用于关联 results 和 statuses 中的同一网页。 |
| `results[].url` | `string` | 网页地址。 |
| `results[].content` | `string` | 按请求指定格式返回的网页正文。 |
| `results[].highlights` | `string[]` | 与查询相关的正文片段，启用片段提取且页面有可用内容时返回。 |
| `results[].extrasMeta` | `object` | 额外的页面元数据。启用 extrasMeta 且数据可用时返回。 |
| `results[].extrasMeta.title` | `string` | 网页标题。 |
| `results[].extrasMeta.url` | `string` | 网页地址。 |
| `results[].extrasMeta.publishTime` | `string` | 页面发布时间。 |
| `results[].extrasMeta.siteName` | `string` | 站点名称。 |
| `results[].extrasMeta.siteIcon` | `string` | 站点图标地址。 |
| `statuses[]` | `object[]` | 每个 URL 对应的抓取状态记录。 |
| `statuses[].id` | `string` | 页面抓取标识，用于关联 results 和 statuses 中的同一网页。 |
| `statuses[].status` | `string` | 此 URL 的抓取结果。 可选值：`success`、`failed`。 |
| `searchTime` | `integer` | 服务端抓取耗时，单位为秒。 |
| `error_code` | `integer` | 请求级状态码。成功响应为 200。 |
| `error_msg` | `string` | 本次请求的诊断信息。 |
| `search_id` | `integer` | 本次请求的追踪编号。 |
| `cost` | `object` | 本次请求的费用。国际接口在费用可用时返回。 |
| `cost.currency` | `string` | 费用使用的币种。 可选值：`USD`。 |
| `cost.total` | `number` | 本次请求的费用，单位为美元。 限制：金额大于或等于 0，最多保留 6 位小数。 |


> 处理批量返回时，先检查 `statuses` 中每个 URL 的状态（`success` / `error`），再按 `id` 匹配 `results` 里提取成功的正文。

## 调用示例

```bash
curl -sS -X POST "https://api.querit.ai/v1/contents" \
  -H "Authorization: Bearer $QUERIT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "urls": [
      "https://docs.python.org/3.13/whatsnew/3.13.html",
      "https://peps.python.org/pep-0703/"
    ],
    "markdown": true,
    "text": false
  }'
```
