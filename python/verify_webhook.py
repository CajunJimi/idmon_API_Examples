"""Verify Idmon webhook signatures (Flask).

    pip install -r python/requirements.txt
    IDMON_WEBHOOK_SECRET=your_secret flask --app python/verify_webhook run --port 8000

Then point your Idmon webhook URL at http://<your-host>:8000/webhook.

Each delivery carries  X-PMP-Signature: sha256=<hex>  — an HMAC-SHA256 of the
RAW request body using your webhook secret. Verify against the raw bytes; never
hash re-serialised JSON (key ordering will break the check).
"""
import hashlib
import hmac
import os

from flask import Flask, request, abort

SECRET = os.environ.get("IDMON_WEBHOOK_SECRET", "").encode()
app = Flask(__name__)


@app.post("/webhook")
def webhook():
    sig_header = request.headers.get("X-PMP-Signature", "")
    if not sig_header.startswith("sha256="):
        abort(400, "missing signature")

    raw = request.get_data()  # RAW bytes — do NOT use request.json here
    expected = "sha256=" + hmac.new(SECRET, raw, hashlib.sha256).hexdigest()

    if not hmac.compare_digest(sig_header, expected):  # constant-time
        abort(401, "bad signature")

    event = request.get_json()
    print("verified:", event.get("event"), event.get("conditionId"))
    return "", 204
