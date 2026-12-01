# Search Filters, Vertical Search & Ranking

通过 `filters`、`rank` 和 `sort` 把检索边界交给代码控制，而不是碰运气。

## 常用筛选组合

- **限定站点**：`filters.sites.include` / `filters.sites.exclude`（Free 各限 1 个站点；接口合计最多 20 个）。
- **时间窗口**：`filters.timeRange.date` 支持相对时间（`d7`、`w2`、`m3`、`y1`）或日期范围（`2026-01-01..2026-03-31`）。
- **垂直检索**：`filters.vertical` 支持 `code`（代码库、技术文档与开发问答）和 `finance`（金融财报与行情资讯）。注意：`vertical: "code"` 时不要传 `rank` 对象。
- **地区与语言**：`filters.geo.countries.include`（17 个国家/地区）和 `filters.languages.include`（8 种语言；Free 账户语言筛选仅限 `english`）。
- **排序偏好**：`rank.preference` 可设 `freshness`（偏重时效）或 `relevance`（偏重相关度）；需要严格按发布时间排序时可设 `sort.pageAge`。

## 示例：只查 Python 官方文档最近一年的改动

```json
{
  "query": "Python 3.13 GIL free-threaded build",
  "count": 5,
  "filters": {
    "vertical": "code",
    "sites": { "include": ["docs.python.org", "peps.python.org"] },
    "timeRange": { "date": "y1" }
  },
  "highlights": true
}
```
