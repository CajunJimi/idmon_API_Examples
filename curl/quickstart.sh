#!/usr/bin/env bash
# Idmon REST quickstart in plain curl.
#
#   export IDMON_API_KEY=pmp_dev_your_key_here
#   ./curl/quickstart.sh
#
# Pipe any line through `jq` for pretty output, e.g. `... | jq .`.

set -euo pipefail
BASE="https://api.idmon.io"
KEY="${IDMON_API_KEY:?set IDMON_API_KEY — email hello@idmon.io for a key}"
auth=(-H "Authorization: Bearer ${KEY}")

echo "### /api/health — your tier + rate-limit window"
curl -fsS "${auth[@]}" "${BASE}/api/health"; echo; echo

echo "### /api/alerts/recent — 5 most recent signals"
curl -fsS "${auth[@]}" "${BASE}/api/alerts/recent?limit=5"; echo; echo

echo "### /api/whales/recent — recent large trades"
curl -fsS "${auth[@]}" "${BASE}/api/whales/recent?limit=5"; echo; echo

echo "### /api/markets/top — top markets by activity"
curl -fsS "${auth[@]}" "${BASE}/api/markets/top?limit=5"; echo; echo

echo "### /api/overview — combined snapshot"
curl -fsS "${auth[@]}" "${BASE}/api/overview"; echo
