# Compliance & Zero Data Retention (ZDR)

- **Zero Data Retention (ZDR)**：企业账户可开启零数据留存，服务端不落盘保存用户的查询词与检索结果。
- **对 Monitors 的影响**：由于定时监控必须在服务端保存查询条件与历史去重指纹，**开启 ZDR 的账户调用任意 `/v1/monitors/*` 接口都会返回 HTTP 403**。
- **合规范围筛选**：`POST /v1/search` 支持 `filters.complianceScene`（可选 `standard`、`strict`、`relaxed`）独立控制结果集合规级别。
