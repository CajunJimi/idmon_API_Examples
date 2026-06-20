// Idmon REST examples (Node 18+, uses global fetch — no deps).
//   IDMON_API_KEY=pmp_dev_your_key_here node node/rest.mjs

const BASE = "https://api.idmon.io";
const KEY = process.env.IDMON_API_KEY;
if (!KEY) {
  console.error("set IDMON_API_KEY — email hello@idmon.io for a key");
  process.exit(1);
}

async function get(path) {
  const r = await fetch(BASE + path, { headers: { Authorization: `Bearer ${KEY}` } });
  if (!r.ok) throw new Error(`${path} -> ${r.status}`);
  return r.json();
}

console.log("health:", await get("/api/health"));

const alerts = await get("/api/alerts/recent?limit=5");
const items = Array.isArray(alerts) ? alerts : alerts.alerts ?? [];
console.log(`recent signals: ${items.length}`);
for (const a of items.slice(0, 5)) console.log("  -", a.alertType, "—", a.question);

const overview = await get("/api/overview");
console.log("overview keys:", Object.keys(overview));
