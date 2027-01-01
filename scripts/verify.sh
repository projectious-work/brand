#!/usr/bin/env bash
set -euo pipefail

# The full verification suite. There is no CI, so this is what "the checks
# passed" means for this repository. Run it before opening a PR and before
# cutting a release (scripts/release.sh runs it automatically).
#
#   ./scripts/verify.sh
#
# Each check names a pattern for the number of items it selected, such as files or
# tests. Without a number above zero the check fails: a check of nothing has not
# passed.

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${ROOT_DIR}"

fail=0
check() {
  local name="$1" items="([1-9][0-9]*) $2"; shift 2
  printf '  %-42s' "${name}"
  if ! output=$("$@" 2>&1); then
    printf '\033[31mFAILED\033[0m\n'
    echo "${output}" | sed 's/^/      /' | tail -25
    fail=1
  elif [[ "${output}" =~ (^|[^0-9.])${items} ]]; then
    printf '\033[32mok\033[0m  %s\n' "${BASH_REMATCH[0]#[^0-9]}"
  else
    printf '\033[31mFAILED\033[0m\n      reported no checked items\n'
    fail=1
  fi
}

build_site() {
  "${ROOT_DIR}/scripts/build-docs.sh" &&
    echo "$(find public -name '*.html' | wc -l) HTML pages"
}

lint() {
  uv run -q ruff check . &&
    echo "$(uv run -q ruff check --show-files . | wc -l) files"
}

echo "Verifying ${ROOT_DIR}"
echo

check "tokens — source and downloads" "SCSS values" bash "${ROOT_DIR}/scripts/check-tokens.sh"
check "App system — tokens and contrast" "contrast pairs" uv run --script "${ROOT_DIR}/scripts/build_app_tokens.py" --check
check "standards theme — source parity" "theme files" uv run --script "${ROOT_DIR}/scripts/build_standards_theme.py" --check
check "social preview — template" "preview images" uv run --script "${ROOT_DIR}/scripts/build_social_preview.py" --check
check "fonts — local and pinned" "pinned WOFF2 files" bash "${ROOT_DIR}/scripts/check-fonts.sh"
check "terminology — page and source" "entries" uv run --script "${ROOT_DIR}/scripts/build_terminology.py" --check
check "brand manifest — source parity" "resources" uv run --script "${ROOT_DIR}/scripts/build_brand_manifest.py" --check
check "site builds" "HTML pages" build_site
check "AI discovery" "pages" node "${ROOT_DIR}/scripts/check-discovery.mjs"
check "MCP tool reference" "tools" uv run --script "${ROOT_DIR}/scripts/build_mcp_reference.py" --check
check "Python — format" "files" uv run -q ruff format --check .
check "Python — lint and SAST" "files" lint
check "Python — types" "source files" uv run -q mypy
check "MCP server — tests" "passed" uv run -q pytest -q
check "secrets, advisories, licences" "packages" "${ROOT_DIR}/scripts/security-scan.sh"
check "company standards" "rules" python3 "${ROOT_DIR}/.standards/standards.py" check
check "contrast — all 3 appearances" "renders" uv run --script "${ROOT_DIR}/scripts/audit_contrast.py" --quiet
check "internal links" "internal links" node "${ROOT_DIR}/scripts/check-links.mjs"

echo
if [[ ${fail} -eq 0 ]]; then
  echo -e "\033[32mAll checks passed.\033[0m"
else
  echo -e "\033[31mVerification failed.\033[0m" >&2
fi
exit ${fail}
