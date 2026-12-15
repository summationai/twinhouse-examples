#!/usr/bin/env bash
# Create a Snowflake twinhouse, run example.py against it, then destroy it.
# Needs: the twinhouse CLI (signed in), jq, python3 with requirements.txt installed.
set -euo pipefail

for tool in twinhouse jq; do
  command -v "$tool" >/dev/null || { echo "$tool is required" >&2; exit 1; }
done
cd "$(dirname "$0")"

set +e
CREATE_JSON="$(twinhouse create --name "examples-snowflake-python" \
  --engine snowflake --seed empty --ttl 1h --json)"
status=$?
set -e
if [ "$status" -ne 0 ]; then
  # On failure the output is an error envelope with "ok": false and no token.
  # Exit code 5 means billing.required: the account has no active plan.
  echo "$CREATE_JSON" >&2
  exit "$status"
fi

# On success the output is {"ok": true, "data": {"id": ..., "token": ..., ...}}.
TWINHOUSE_ID="$(jq -er '.data.id' <<<"$CREATE_JSON")" || {
  echo "Couldn't read the twinhouse id; it stops when its 1h TTL ends." >&2
  exit 1
}
trap 'twinhouse destroy "$TWINHOUSE_ID"' EXIT

TWINHOUSE_TOKEN="$(jq -er '.data.token' <<<"$CREATE_JSON")"
export TWINHOUSE_TOKEN
unset CREATE_JSON

python3 example.py
