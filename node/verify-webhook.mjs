// Verify Idmon webhook signatures (Express).
//   npm install
//   IDMON_WEBHOOK_SECRET=your_secret node node/verify-webhook.mjs
// Then point your Idmon webhook URL at http://<your-host>:8000/webhook
//
// Each delivery carries  X-PMP-Signature: sha256=<hex>  — an HMAC-SHA256 of the
// RAW request body using your webhook secret. Verify the raw bytes; never hash
// re-serialised JSON (key ordering will break the check).
import express from "express";
import crypto from "node:crypto";

const SECRET = process.env.IDMON_WEBHOOK_SECRET ?? "";
const app = express();

// express.raw keeps the body as a Buffer so the HMAC matches byte-for-byte.
app.post("/webhook", express.raw({ type: "*/*" }), (req, res) => {
  const sig = req.get("X-PMP-Signature") ?? "";
  const expected = "sha256=" + crypto.createHmac("sha256", SECRET).update(req.body).digest("hex");

  const ok =
    sig.length === expected.length &&
    crypto.timingSafeEqual(Buffer.from(sig), Buffer.from(expected));
  if (!ok) return res.status(401).send("bad signature");

  const event = JSON.parse(req.body.toString());
  console.log("verified:", event.event, event.conditionId);
  res.status(204).end();
});

app.listen(8000, () => console.log("listening on http://localhost:8000/webhook"));
