# Deprecated Fields Migration

旧版 Search 请求里的两个字段仍保持兼容，新接入请改用替代字段：

## 1. `profile` -> `type`

| 旧写法 `profile.queryPlanType` | 旧写法 `profile.rankMode` | 推荐新写法 |
| --- | --- | --- |
| `fast` | `pro` | `type: "pro"`（默认，可省略） |
| `deep` | `pro` | `type: "deep"` |
| `fast` | `fast` | `type: "turbo"` |

## 2. `chunksPerDoc` -> `highlights`

不再用 `chunksPerDoc` 按固定数量切块，改用 `highlights` 提取与查询最相关的原文片段，并可自定义片段提取问题和字符上限：

```json
{
  "query": "Next.js 16 caching API changes",
  "highlights": {
    "query": "What replaced unstable_cache?",
    "maxCharacters": 400
  }
}
```
