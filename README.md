# Idmon API — examples

Working examples for the [Idmon](https://idmon.io) API — real-time
prediction-market intelligence (signals + calibrated, on-chain-anchored
resolution truth across Polymarket, Kalshi and beyond) over **REST**,
**WebSocket**, and **signed webhooks**.

> Need a key? Email **hello@idmon.io** for an API key, a developer key to try,
> or a free test channel for your Discord. Full reference: **https://idmon.io/docs**

- **Base URL:** `https://api.idmon.io`
- **Auth:** `Authorization: Bearer <your-api-key>` on every `/api/*` request
- The free `/public/*` endpoints need no key; `/api/*` and the WebSocket are keyed.

```bash
# Fastest possible check — verify your key:
curl -H "Authorization: Bearer pmp_dev_your_key_here" https://api.idmon.io/api/health
```

## Examples in this repo

| Language | REST | WebSocket | Verify webhook |
|---|---|---|---|
| **curl** | [`curl/quickstart.sh`](curl/quickstart.sh) | — | — |
| **Python** | [`python/rest.py`](python/rest.py) | [`python/websocket.py`](python/websocket.py) | [`python/verify_webhook.py`](python/verify_webhook.py) |
| **Node.js** | [`node/rest.mjs`](node/rest.mjs) | [`node/websocket.mjs`](node/websocket.mjs) | [`node/verify-webhook.mjs`](node/verify-webhook.mjs) |

Copy `.env.example` to `.env` and drop in your key (and webhook secret, for the
verification examples).

## REST endpoints

All are `GET` under `https://api.idmon.io`, Bearer-authenticated.

| Endpoint | Returns |
|---|---|
| `/api/health` | Service status + your tier and rate-limit window |
| `/api/alerts/recent?limit=50` | Recent signals (whale flow, movers, mispricing…) |
| `/api/alerts/counts?hours=24` | Alert counts by type over a window |
| `/api/whales/recent?limit=50` | Recent large trades |
| `/api/whales/stats` | Whale-activity aggregates |
| `/api/markets/top?limit=10` | Top markets by activity |
| `/api/wallets/top?n=10` | Top wallets by performance |
| `/api/overview` | Combined dashboard snapshot |

## WebSocket

```
wss://api.idmon.io/ws?key=<your-api-key>
```
Optional filters: `&types=volume_surge,whale_trade&minVolume=50000`.

Server messages are JSON with a `type`: `connected` (on open), `alert` (a live
signal), and `ping` (keep-alive). Close codes: **4001** invalid/rate-limited key,
**4003** your plan has no WebSocket, **4008** connection limit reached.

## Webhooks

For push delivery, Idmon `POST`s each signal to your URL with an
`X-PMP-Signature: sha256=<hex>` header — an HMAC-SHA256 of the **raw request
body** using your webhook secret. **Always verify against the raw bytes**, not
re-serialised JSON (key ordering will break the HMAC). See the `verify_webhook`
examples.

## Rate limits (by plan)

| Plan | REST | WebSocket |
|---|---|---|
| Operator | push-only (webhooks) | — |
| Developer | 10,000/day · 10/s | 5 connections |
| Enterprise | unlimited · 50/s | 25 connections |

## Links

- Site: https://idmon.io
- Docs: https://idmon.io/docs
- Contact: hello@idmon.io

MIT licensed — see [LICENSE](LICENSE).
