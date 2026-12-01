# 04 · 行业情报 / 顶会论文增量监控机器人

用 Querit Monitors 代替自己写定时爬虫 + 去重数据库。服务端按周期自动搜索并与历史去重，你只需读取 `recent` 接口里的新增事件并推送到 Slack / 飞书 / 钉钉 Webhook。

## 限制提示

- 已开启零数据留存（ZDR）的账户无法使用 Monitors 接口（返回 HTTP 403）。
- 每次自动执行或手动 `trigger` 计 1 次搜索。

## 快速运行

```bash
export QUERIT_API_KEY="qr-..."
export WEBHOOK_URL="https://hooks.slack.com/services/..."   # 可选，不设则打印到终端

# 创建监控并立刻触发首轮检测
python main.py create "arXiv Agent Grounding Papers" "LLM agent web search grounding" arxiv.org

# 读取已有监控的最近增量并推送
python main.py poll <MONITOR_ID>

# Node.js 版本
node main.mjs create "arXiv Agent Grounding Papers" "LLM agent web search grounding" arxiv.org
node main.mjs poll <MONITOR_ID>
```
