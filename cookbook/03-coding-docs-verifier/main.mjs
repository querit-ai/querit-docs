// Verify library APIs against official docs via Querit Code Search (Node.js 20+).

const QUERIT_KEY = process.env.QUERIT_API_KEY;
const query = process.argv[2] || "Python 3.11 asyncio TaskGroup create_task eager_start";
const domain = process.argv[3] || "docs.python.org";

async function main() {
  const headers = {
    Authorization: `Bearer ${QUERIT_KEY}`,
    "Content-Type": "application/json",
  };

  // Omit `rank` when filters.vertical is "code".
  const resp = await fetch("https://api.querit.ai/v1/search", {
    method: "POST",
    headers,
    body: JSON.stringify({
      query,
      count: 5,
      filters: {
        vertical: "code",
        sites: { include: [domain] },
      },
      highlights: {
        query: `Exact parameter signature and version added for ${query}`,
        maxCharacters: 500,
      },
    }),
  });
  if (!resp.ok) throw new Error(`Search failed (${resp.status}): ${await resp.text()}`);

  const hits = (await resp.json()).results?.result || [];
  for (const [i, item] of hits.entries()) {
    console.log(`[${i + 1}] ${item.title}\n    ${item.url}\n    ${item.highlights || item.snippet || ""}\n`);
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
