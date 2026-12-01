// Grounded Q&A Agent (Node.js 20+, zero third-party dependencies).

const QUERIT_KEY = process.env.QUERIT_API_KEY;
const OPENAI_KEY = process.env.OPENAI_API_KEY;
const OPENAI_BASE = (process.env.OPENAI_BASE_URL || "https://api.openai.com/v1").replace(/\/$/, "");
const MODEL = process.env.OPENAI_MODEL || "gpt-4o-mini";

const TOOLS = [
  {
    type: "function",
    function: {
      name: "web_search",
      description: "Search the live web with Querit and return cited highlights.",
      parameters: {
        type: "object",
        properties: {
          query: { type: "string" },
          count: { type: "integer", default: 5 },
          time_range: { type: "string", description: "Optional window such as d7, m1, y1." },
        },
        required: ["query"],
      },
    },
  },
];

async function queritSearch({ query, count = 5, time_range }) {
  const body = {
    query,
    type: "pro",
    count,
    highlights: { query, maxCharacters: 400 },
  };
  if (time_range) body.filters = { timeRange: { date: time_range } };

  const resp = await fetch("https://api.querit.ai/v1/search", {
    method: "POST",
    headers: {
      Authorization: `Bearer ${QUERIT_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(body),
  });
  if (!resp.ok) throw new Error(`Querit error ${resp.status}: ${await resp.text()}`);
  const data = await resp.json();
  return (data.results?.result || []).map((r) => ({
    title: r.title,
    url: r.url,
    published: r.page_age || "",
    excerpt: r.highlights || r.snippet || "",
  }));
}

async function chatCompletion(messages) {
  const resp = await fetch(`${OPENAI_BASE}/chat/completions`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${OPENAI_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ model: MODEL, messages, tools: TOOLS, tool_choice: "auto" }),
  });
  if (!resp.ok) throw new Error(`LLM error ${resp.status}: ${await resp.text()}`);
  return resp.json();
}

async function main() {
  const question = process.argv.slice(2).join(" ") || "What changed in Python 3.13 regarding the GIL?";
  const messages = [
    {
      role: "system",
      content: "Use web_search to ground facts. Cite claims inline as [1], [2] and list source URLs.",
    },
    { role: "user", content: question },
  ];

  for (let i = 0; i < 4; i++) {
    const data = await chatCompletion(messages);
    const msg = data.choices[0].message;
    if (!msg.tool_calls?.length) {
      console.log(msg.content);
      return;
    }
    messages.push(msg);
    for (const call of msg.tool_calls) {
      const args = JSON.parse(call.function.arguments);
      const hits = await queritSearch(args);
      messages.push({ role: "tool", tool_call_id: call.id, content: JSON.stringify(hits) });
    }
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
