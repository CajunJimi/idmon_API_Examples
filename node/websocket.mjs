// Idmon real-time WebSocket stream (requires Developer+ plan).
//   npm install
//   IDMON_API_KEY=pmp_dev_your_key_here node node/websocket.mjs
import WebSocket from "ws";

const KEY = process.env.IDMON_API_KEY;
if (!KEY) {
  console.error("set IDMON_API_KEY");
  process.exit(1);
}

// Append &types=volume_surge,whale_trade&minVolume=50000 to filter server-side.
const ws = new WebSocket(`wss://api.idmon.io/ws?key=${KEY}`);

ws.on("open", () => console.log("connected, listening for signals…  (Ctrl-C to stop)"));

ws.on("message", (data) => {
  const msg = JSON.parse(data.toString());
  if (msg.type === "alert") {
    console.log("ALERT:", msg.alertType ?? "?", "—", msg.question ?? "");
  } else if (msg.type === "connected") {
    console.log("server: connected");
  }
  // msg.type === "ping" is keep-alive — ignore.
});

ws.on("close", (code, reason) => {
  // 4001 invalid/rate-limited key · 4003 no WebSocket on your plan · 4008 connection limit
  console.error(`connection closed: ${code} ${reason}`);
});

ws.on("error", (e) => console.error("error:", e.message));
