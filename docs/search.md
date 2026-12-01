# Search API (`POST /v1/search`)

输入自然语言问题或关键词，实时返回按相关性排序的网页结果。默认返回标题、URL 与摘要；需要精准引文或正文时可按需开启 `highlights`、`needContent` 或 `needMarkdown`。

- **Endpoint**: `POST https://api.querit.ai/v1/search`
- **Auth**: `Authorization: Bearer <QUERIT_API_KEY>`
- **配额参考**: Free 每秒最多 1 次、单次最多 10 条；标准 PAYG 每秒最多 10 次、单次最多 20 条；Enterprise 按合同约定。

## 请求参数

| 参数 | 类型 | 必填/默认 | 说明 |
| --- | --- | --- | --- |
| `query` | `string` | 必填 | 用于检索网页的自然语言查询。 |
| `type` | `string` | 可选 (默认 `pro`) | 选择本次请求的搜索模式。新接入使用此字段。 可选值：`pro`、`turbo`、`deep`。 |
| `count` | `integer` | 可选 (默认 `10`) | 单次搜索最多返回的网页条数。 限制：单次请求最多返回 100 条，实际数量受套餐限制：Free 最多 10 条，标准 PAYG 最多 20 条。 |
| `from` | `integer` | 可选 (默认 `0`) | 结果起始偏移量。from 为 5、count 为 10 时，跳过前 5 条，最多返回接下来的 10 条。 |
| `highlights` | `boolean | object` | 可选 | 指定如何从网页正文提取与查询相关的片段。传 true 时使用搜索查询；传对象时可设置下列字段。 |
| `highlights.query` | `string` | 可选 (默认 `顶层 query`) | 用于选择相关片段的查询。 |
| `highlights.maxCharacters` | `integer` | 可选 (默认 `由模型选择`) | 每个提取片段的字符长度。 限制：100–8000 |
| `needContent` | `boolean` | 可选 (默认 `false`) | 是否在搜索结果中返回网页纯文本正文。 |
| `contentMaxChars` | `integer | null` | 可选 (默认 `可用全文`) | 每条结果中 sentence 数组的正文总字符上限，按 Unicode 码点计数。 限制：1–1,000,000 个 Unicode 码点。仅接受整数或 null；0、小数、数字字符串及超上限值均无效。 |
| `needMarkdown` | `boolean` | 可选 (默认 `false`) | 是否在搜索结果中返回 Markdown 摘要或正文。 |
| `filters` | `object` | 可选 | 限制参与检索的网页范围。仅填写需要的筛选条件。 |
| `filters.sites.include` | `string[]` | 可选 | 仅返回指定站点的结果。传空数组表示不限制站点。 限制：Free 的包含列表最多 1 个站点。接口的包含列表与排除列表合计最多 20 个站点。 |
| `filters.sites.exclude` | `string[]` | 可选 | 排除指定站点的结果。 限制：Free 的排除列表最多 1 个站点。接口的包含列表与排除列表合计最多 20 个站点。 |
| `filters.timeRange.date` | `string` | 可选 | 按最近一段时间或起止日期筛选网页。d、w、m、y 分别表示天、周、月、年，数量写在单位后，例如 d7。日期区间写作 YYYY-MM-DDtoYYYY-MM-DD；筛选某一天时，两端填写同一日期。 |
| `filters.geo.countries.include` | `string[]` | 可选 | 仅返回所选国家的网页，支持多选。 共 17 个可选值（如 `argentina`、`australia`、`brazil`、`canada`、`colombia` 等，完整枚举见 OpenAPI）。 |
| `filters.languages.include` | `string[]` | 可选 | 仅返回所选语言的网页，支持多选。 共 8 个可选值（如 `english`、`japanese`、`korean`、`german`、`french` 等，完整枚举见 OpenAPI）。 |
| `filters.vertical` | `string` | 可选 (默认 `通用搜索`) | 限定本次搜索的内容领域。 可选值：`code`、`finance`。 |
| `filters.resourceTags.include` | `string[]` | 可选 | 限定代码搜索返回的资源类型。 可选值：`github`、`qa`。 |
| `filters.complianceScene` | `string` | 可选 (默认 `abroad`) | 选择结果集的合规范围。该设置与网页语言、来源国家分别控制。 可选值：`abroad`、`domestic`、`all`。 |
| `rank` | `object` | 可选 | 调整搜索结果的排序偏好。 |
| `rank.preference` | `string` | 必填 | 指定在默认排序基础上提高哪一项因素的权重。 可选值：`relevance`、`freshness`。 |
| `doc` | `object` | 可选 | 选择响应中的附加内容。 |
| `doc.include.images` | `boolean` | 可选 (默认 `false`) | 是否请求网页图片。 |
| `sort` | `object` | 可选 | 指定结果顺序。 |
| `sort.pageAge` | `string` | 可选 | 按网页发布或更新时间排序。若需可复现的严格时间序列，可解析响应中的 page_age 并在客户端排序。 |

> 兼容旧版字段：`profile`（已由 `type` 取代）和 `chunksPerDoc`（已由 `highlights` 取代），详见 [Deprecated Fields](https://raw.githubusercontent.com/querit-ai/querit-docs/main/docs/deprecated.md)。

## 响应字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `results.result[]` | `object[]` | results 对象中的网页列表。数组中的每一项代表一条搜索结果。 |
| `results.result[].url` | `string` | 网页地址。 |
| `results.result[].title` | `string` | 网页标题。 |
| `results.result[].snippet` | `string` | 网页摘要。 |
| `results.result[].page_age` | `string` | 结果中的网页时间，采用 UTC。 |
| `results.result[].site_name` | `string` | 站点名称。 |
| `results.result[].site_icon` | `string` | 站点图标地址。 |
| `results.result[].highlights` | `string[]` | 与查询相关的网页原文片段。 |
| `results.result[].sentence` | `string[]` | 网页纯文本正文，按句返回。 |
| `results.result[].snippet_markdown` | `string[]` | Markdown 格式的摘要片段。 |
| `results.result[].content_markdown` | `string` | Markdown 格式的整篇正文。 |
| `error_code` | `integer` | 请求级状态码。成功响应为 200。 |
| `error_msg` | `string` | 本次请求的诊断信息。 |
| `search_id` | `integer` | 本次请求的追踪编号。 |
| `cost` | `object` | 本次请求的费用。国际接口在费用可用时返回。 |
| `cost.currency` | `string` | 费用使用的币种。 可选值：`USD`。 |
| `cost.total` | `number` | 本次请求的费用，单位为美元。 限制：金额大于或等于 0，最多保留 6 位小数。 |
| `took` | `string` | 服务端处理请求的耗时。 |
| `query_context` | `object` | 本次搜索实际使用的查询信息。 |
| `query_context.query` | `string` | 实际执行的搜索词。 |


## 最小调用示例

### cURL

```bash
curl -sS -X POST "https://api.querit.ai/v1/search" \
  -H "Authorization: Bearer $QUERIT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "OpenAI Responses API tool calling changes",
    "type": "pro",
    "count": 5,
    "highlights": {
      "query": "How are function tools defined and returned?",
      "maxCharacters": 400
    },
    "filters": {
      "timeRange": { "date": "m6" }
    }
  }'
```

### Python

```python
import os
import requests

resp = requests.post(
    "https://api.querit.ai/v1/search",
    headers={"Authorization": f"Bearer {os.environ['QUERIT_API_KEY']}"},
    json={
        "query": "OpenAI Responses API tool calling changes",
        "count": 5,
        "highlights": True,
    },
    timeout=30,
)
resp.raise_for_status()
for item in resp.json()["results"]["result"]:
    print(item["title"], "->", item["url"])
```

### JavaScript (Node.js 20+)

```javascript
const resp = await fetch("https://api.querit.ai/v1/search", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.QUERIT_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    query: "OpenAI Responses API tool calling changes",
    count: 5,
    highlights: true,
  }),
});
const data = await resp.json();
console.log(data.results.result);
```
