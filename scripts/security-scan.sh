#!/usr/bin/env bash
set -euo pipefail

# Scan for secrets, known vulnerabilities, and licences that are not allowed.
# The scans need the network, except for the secret scan.
#
#   ./scripts/security-scan.sh
#
# A new secret finding that is a false positive goes into .secrets.baseline:
#   uvx detect-secrets@1.5.0 scan --baseline .secrets.baseline

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${ROOT_DIR}"

SCANNER="detect-secrets@1.5.0"
PIP_AUDIT="pip-audit@2.9.0"

work="$(mktemp -d)"
trap 'rm -rf "${work}"' EXIT

# A scan of nothing has not passed.
report() {
  echo "$1: $2 checked"
  [[ "$2" -gt 0 ]] || { echo "$1: nothing to check" >&2; exit 1; }
}

git ls-files -z -- ':!.standards' ':!*.lock' ':!*go.sum' ':!.secrets.baseline' \
  > "${work}/files"
report "Files for secrets" "$(tr -cd '\0' < "${work}/files" | wc -c)"
xargs -0 uvx -q --from "${SCANNER}" detect-secrets-hook \
  --baseline .secrets.baseline < "${work}/files"

uv export -q --script mcp/brand_server.py -o "${work}/mcp.txt"
uv export -q --all-groups --no-emit-project -o "${work}/dev.txt"
for list in mcp dev; do
  report "Dependencies of ${list}" "$(grep -c == "${work}/${list}.txt" || true)"
  uvx -q "${PIP_AUDIT}" -r "${work}/${list}.txt" --disable-pip --require-hashes
done

# The development environment has every package of the server too.
echo "Licences"
uv run -q python scripts/check_licences.py
