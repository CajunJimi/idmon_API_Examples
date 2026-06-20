"""Idmon real-time WebSocket stream (requires Developer+ plan).

    pip install -r python/requirements.txt
    IDMON_API_KEY=pmp_dev_your_key_here python python/websocket.py
"""
import asyncio
import json
import os
import sys

import websockets

KEY = os.environ.get("IDMON_API_KEY")
if not KEY:
    sys.exit("set IDMON_API_KEY")

# Append &types=volume_surge,whale_trade&minVolume=50000 to filter server-side.
URL = f"wss://api.idmon.io/ws?key={KEY}"


async def main() -> None:
    async with websockets.connect(URL) as ws:
        print("connected, listening for signals…  (Ctrl-C to stop)")
        async for raw in ws:
            msg = json.loads(raw)
            kind = msg.get("type")
            if kind == "connected":
                print("server: connected")
            elif kind == "ping":
                pass  # keep-alive, ignore
            elif kind == "alert":
                print("ALERT:", msg.get("alertType", "?"), "—", msg.get("question", json.dumps(msg)[:120]))
            else:
                print(msg)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except websockets.exceptions.ConnectionClosed as e:
        # 4001 invalid/rate-limited key · 4003 no WebSocket on your plan · 4008 connection limit
        sys.exit(f"connection closed: {e.code} {e.reason}")
    except KeyboardInterrupt:
        pass
