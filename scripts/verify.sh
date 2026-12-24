#!/usr/bin/env bash
set -euo pipefail

# The full verification suite. There is no CI, so this is what "the checks
# passed" means for this repository. Run it before opening a PR and before
# cutting a release (scripts/release.sh runs it automatically).
#
#   ./scripts/verify.sh

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${ROOT_DIR}"

fail=0
check() {
  local name="$1"; shift
  printf '  %-42s' "${name}"
  if output=$("$@" 2>&1); then
    printf '\033[32mok\033[0m\n'
  else
    printf '\033[31mFAILED\033[0m\n'
    echo "${output}" | sed 's/^/      /' | tail -25
    fail=1
  fi
}

echo "Verifying ${ROOT_DIR}"
echo

check "tokens — source and downloads" bash "${ROOT_DIR}/scripts/check-tokens.sh"
check "App system — tokens and contrast" uv run --script "${ROOT_DIR}/scripts/build_app_tokens.py" --check
check "fonts — local and pinned"      bash "${ROOT_DIR}/scripts/check-fonts.sh"
check "terminology — page and source" uv run --script "${ROOT_DIR}/scripts/build_terminology.py" --check
check "brand manifest — source parity" uv run --script "${ROOT_DIR}/scripts/build_brand_manifest.py" --check
check "site builds"                 "${ROOT_DIR}/scripts/build-docs.sh"
check "AI discovery"                node "${ROOT_DIR}/scripts/check-discovery.mjs"
check "MCP tool reference"           uv run --script "${ROOT_DIR}/scripts/build_mcp_reference.py" --check
check "Python — format"              uv run -q ruff format --check .
check "Python — lint and SAST"       uv run -q ruff check .
check "Python — types"               uv run -q mypy
check "MCP server — tests"           uv run -q pytest -q
check "secrets, advisories, licences" "${ROOT_DIR}/scripts/security-scan.sh"
check "company standards"            python3 "${ROOT_DIR}/.standards/standards.py" check
check "contrast — all 3 appearances" uv run --script "${ROOT_DIR}/scripts/audit_contrast.py" --quiet
check "internal links"               node "${ROOT_DIR}/scripts/check-links.mjs"

echo
if [[ ${fail} -eq 0 ]]; then
  echo -e "\033[32mAll checks passed.\033[0m"
else
  echo -e "\033[31mVerification failed.\033[0m" >&2
fi
exit ${fail}
