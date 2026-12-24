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

echo "Secrets"
git ls-files -z -- ':!.standards' ':!*.lock' ':!*go.sum' ':!.secrets.baseline' \
  | xargs -0 uvx -q --from "${SCANNER}" detect-secrets-hook \
      --baseline .secrets.baseline

uv export -q --script mcp/brand_server.py -o "${work}/mcp.txt"
uv export -q --all-groups --no-emit-project -o "${work}/dev.txt"
for list in mcp dev; do
  echo "Dependencies of ${list}"
  uvx -q "${PIP_AUDIT}" -r "${work}/${list}.txt" --disable-pip --require-hashes
done

# The development environment has every package of the server too.
echo "Licences"
uv run -q python scripts/check_licences.py
