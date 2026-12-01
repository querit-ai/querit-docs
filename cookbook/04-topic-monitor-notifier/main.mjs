// Create and poll a Querit Monitor (Node.js 20+, zero dependencies).

const API_BASE = "https://api.querit.ai";
const HEADERS = {
  Authorization: `Bearer ${process.env.QUERIT_API_KEY}`,
  "Content-Type": "application/json",
};

async function createAndTrigger(name, query, site) {
  const search = { query, count: 10 };
  if (site) search.filters = { sites: { include: [site] } };

  const resp = await fetch(`${API_BASE}/v1/monitors`, {
    method: "POST",
    headers: HEADERS,
    body: JSON.stringify({ name, schedule: { type: "interval", period: "6h" }, search }),
  });
  if (!resp.ok) throw new Error(`Create failed (${resp.status}): ${await resp.text()}`);
  const { data } = await resp.json();
  console.log("Created monitor:", data.monitor_id);

  const trig = await fetch(`${API_BASE}/v1/monitors/${data.monitor_id}/trigger`, {
    method: "POST",
    headers: HEADERS,
  });
  if (!trig.ok) throw new Error(`Trigger failed (${trig.status}): ${await trig.text()}`);
  console.log("Triggered execution:", (await trig.json()).data);
}

async function pollRecent(monitorId) {
  const resp = await fetch(`${API_BASE}/v1/monitors/${monitorId}/executions/recent?limit=3`, {
    headers: HEADERS,
  });
  if (!resp.ok) throw new Error(`Poll failed (${resp.status}): ${await resp.text()}`);
  const items = (await resp.json()).data?.items || [];

  const lines = [];
  for (const entry of items) {
    for (const ev of entry.events || []) {
      const p = ev.payload || {};
      if (p.url) lines.push(`- ${p.title || "Untitled"}\n  ${p.url}`);
    }
  }
  if (!lines.length) {
    console.log("No new results in recent executions.");
    return;
  }

  const text = `Querit Monitor ${monitorId} found ${lines.length} new page(s):\n${lines.join("\n")}`;
  if (process.env.WEBHOOK_URL) {
    await fetch(process.env.WEBHOOK_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    console.log("Delivered notification to webhook.");
  } else {
    console.log(text);
  }
}

const [cmd, a, b, c] = process.argv.slice(2);
if (cmd === "create" && a && b) createAndTrigger(a, b, c);
else if (cmd === "poll" && a) pollRecent(a);
else console.log("Usage:\n  node main.mjs create <name> <query> [site]\n  node main.mjs poll <monitor_id>");
