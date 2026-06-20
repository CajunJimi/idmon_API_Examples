"""Idmon REST examples.

    pip install -r python/requirements.txt
    IDMON_API_KEY=pmp_dev_your_key_here python python/rest.py
"""
import os
import sys
import requests

BASE = "https://api.idmon.io"
KEY = os.environ.get("IDMON_API_KEY")
if not KEY:
    sys.exit("set IDMON_API_KEY — email hello@idmon.io for a key")

session = requests.Session()
session.headers["Authorization"] = f"Bearer {KEY}"


def get(path: str):
    r = session.get(BASE + path, timeout=15)
    r.raise_for_status()
    return r.json()


if __name__ == "__main__":
    print("health:", get("/api/health"))

    alerts = get("/api/alerts/recent?limit=5")
    items = alerts if isinstance(alerts, list) else alerts.get("alerts", [])
    print(f"recent signals: {len(items)}")
    for a in items[:5]:
        print("  -", a.get("alertType"), "—", a.get("question"))

    whales = get("/api/whales/recent?limit=5")
    print("recent whale trades:", len(whales if isinstance(whales, list) else whales.get("whales", [])))

    overview = get("/api/overview")
    print("overview keys:", list(overview.keys()) if isinstance(overview, dict) else overview)
