# 03 · Coding Agent 代码与版本文档核查

写代码最怕模型凭旧记忆编造参数。这个配方用 Querit 的代码垂直检索（`filters.vertical: "code"`）配合官方域名限定（`filters.sites.include`）和 `highlights.query`，精准定位目标版本的官方文档段落，需要完整签名时再调 `POST /v1/contents` 读原文。

## 注意事项

- 当 `filters.vertical` 设为 `"code"` 时，**不要传入 `rank` 对象**，否则接口返回 HTTP 400。

## 快速运行

```bash
export QUERIT_API_KEY="qr-..."

python main.py "Python 3.11 asyncio TaskGroup create_task eager_start" docs.python.org
node main.mjs "Python 3.11 asyncio TaskGroup create_task eager_start" docs.python.org
```
