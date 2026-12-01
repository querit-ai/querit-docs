// Two-stage Deep Research pipeline (Node.js 20+, zero dependencies).

const QUERIT_KEY = process.env.QUERIT_API_KEY;
const OPENAI_KEY = process.env.OPENAI_API_KEY;
const OPENAI_BASE = (process.env.OPENAI_BASE_URL || "https://api.openai.com/v1").replace(/\/$/, "");
const MODEL = process.env.OPENAI_MODEL || "gpt-4o-mini";

async function postQuerit(path, body) {
  const resp = await fetch(`https://api.querit.ai${path}`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${QUERIT_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(body),
  });
  if (!resp.ok) throw new Error(`${path} failed (${resp.status}): ${await resp.text()}`);
  return resp.json();
}

async function main() {
  const topic = process.argv.slice(2).join(" ") || "Compare NVDA vs AMD data center GPU revenue growth";

  // 1. Discover high-signal URLs with deep search
  const search = await postQuerit("/v1/search", {
    query: topic,
    type: "deep",
    count: 6,
    filters: { timeRange: { date: "y1" } },
  });
  const urls = (search.results?.result || []).map((r) => r.url).filter(Boolean).slice(0, 5);

  // 2. Fetch full Markdown for selected URLs and filter by per-URL status
  const contents = await postQuerit("/v1/contents", { urls, markdown: true, text: false });
  const okIds = new Set((contents.statuses || []).filter((s) => s.status === "success").map((s) => s.id));
  const pages = (contents.results || [])
    .filter((r) => okIds.has(r.id) && r.markdown)
    .map((r, idx) => `### Source [${idx + 1}] ${r.title || r.url}\nURL: ${r.url}\n\n${r.markdown.slice(0, 6000)}`);

  if (!pages.length) throw new Error("No pages extracted successfully.");

  // 3. Synthesize structured cited brief
  const resp = await fetch(`${OPENAI_BASE}/chat/completions`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${OPENAI_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      model: MODEL,
      messages: [
        {
          role: "system",
          content: "Write a concise research brief using ONLY these sources. Cite claims inline as [1][2].",
        },
        { role: "user", content: `Topic: ${topic}\n\n${pages.join("\n\n")}` },
      ],
    }),
  });
  const llm = await resp.json();
  console.log(llm.choices[0].message.content);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
