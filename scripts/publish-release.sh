#!/usr/bin/env bash
set -euo pipefail

# Tag and publish an approved release from any clone, without changing its files.
#
#   ./scripts/publish-release.sh v1.0.0            # evaluate, tag, publish
#   ./scripts/publish-release.sh v1.0.0 --dry-run  # stop before the evaluation
#
# Run it after the release pull request "chore(release): v1.0.0" is merged. The
# description comes from docs/releases/v1.0.0.md in that commit. The script checks
# the commit out into a temporary folder, runs the agent evaluation there, creates
# the tag, and publishes the GitHub release. It does not deploy the site; see
# scripts/release.sh for the variant that verifies and deploys as well.
#
# Needs git, uv, the GitHub CLI with write access, and a signed-in Claude Code.

REPO="projectious-work/brand"
VERSION="${1:-}"
MODE="${2:-}"

die() { echo "error: $*" >&2; exit 1; }

[[ "${VERSION}" =~ ^v[0-9]+\.[0-9]+\.[0-9]+(-[0-9A-Za-z.-]+)?$ ]] \
  || die "usage: $0 vX.Y.Z [--dry-run]"
[[ -z "${MODE}" || "${MODE}" == "--dry-run" ]] || die "unknown option: ${MODE}"

cd "$(dirname "${BASH_SOURCE[0]}")/.."
for tool in git uv gh claude; do
  [[ "${MODE}" == "--dry-run" ]] || command -v "${tool}" >/dev/null \
    || die "${tool} is not installed"
done

if [[ "${MODE}" != "--dry-run" ]]; then
  gh api "repos/${REPO}" --jq .permissions.push 2>/dev/null | grep -qx true \
    || die "the GitHub CLI cannot write to ${REPO}; run: gh auth login"
  if gh release view "${VERSION}" --repo "${REPO}" >/dev/null 2>&1; then
    echo "${VERSION} is already published."
    exit 0
  fi
fi

git fetch --quiet origin main
# The squash commit of the release pull request on main.
COMMIT="$(git log origin/main --format='%H %s' |
  awk -v s="chore(release): ${VERSION} (#" 'index($0, s) == 42 && !c { c = $1 } END { print c }')"
[[ -n "${COMMIT}" ]] || die "the release pull request for ${VERSION} is not merged yet"

work="$(mktemp -d)"
cleanup() {
  git worktree remove --force "${work}/brand" 2>/dev/null || true
  rm -rf "${work}"
}
trap cleanup EXIT
git worktree add --quiet --detach "${work}/brand" "${COMMIT}"

NOTES="${work}/brand/docs/releases/${VERSION}.md"
[[ -s "${NOTES}" ]] || die "commit ${COMMIT} has no docs/releases/${VERSION}.md"
TITLE="$(sed -n '1s/^# //p' "${NOTES}")"
[[ "${TITLE}" == *"${VERSION}"* ]] || die "the first line of the notes must be '# <title>'"
grep -q "^  version: \"${VERSION}\"$" "${work}/brand/src/hugo.yaml" \
  || die "commit ${COMMIT} is not prepared for ${VERSION}"

echo "Release: ${TITLE}"
echo "Commit:  ${COMMIT}"
if [[ "${MODE}" == "--dry-run" ]]; then
  echo "Dry run: nothing was evaluated, tagged, or published."
  exit 0
fi

echo "Agent evaluation (about two minutes)"
(cd "${work}/brand" && uv run --quiet python tests/evaluate_mcp.py)

if ! gh api "repos/${REPO}/git/ref/tags/${VERSION}" >/dev/null 2>&1; then
  tag="$(gh api -X POST "repos/${REPO}/git/tags" -f tag="${VERSION}" \
    -f message="Release ${VERSION}" -f object="${COMMIT}" -f type=commit --jq .sha)"
  gh api -X POST "repos/${REPO}/git/refs" -f "ref=refs/tags/${VERSION}" -f sha="${tag}" --jq .ref
fi
tail -n +2 "${NOTES}" | gh release create "${VERSION}" --repo "${REPO}" --verify-tag \
  --title "${TITLE}" --notes-file - --latest
