#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${ROOT_DIR}"

if rg -n 'fonts\.(googleapis|gstatic)\.com' \
  README.md CONTRIBUTING.md scripts src; then
  echo "Remote Google Fonts dependency found in shipped material." >&2
  exit 1
fi

# Source Sans 3 and IBM Plex Mono have reserved font names. Only the unchanged files of Adobe and IBM may
# carry them, so do not replace these with subsets.
sha256sum --check <<'EOF'
153fc85b70298beeb1d61a5f723331649e7f23bb77302a66e61cb3e2fbdb5e79  src/static/fonts/brand/plus-jakarta-sans-latin-variable.woff2
5f16566f7a40d39b339ad26be151fa5a1ab1f0c2574c7a2e619765584a1acbd8  src/static/fonts/brand/source-sans-3-latin-variable.woff2
ba204497f16b6d334cee9d1e963a831b73e3a56e1d6300a8489d18df7214b350  src/static/fonts/brand/ibm-plex-mono-latin-400.woff2
33faf307fa6031fb4062276d7320a6d632de890cbb347576fd80cfa01077bc25  src/static/fonts/brand/ibm-plex-mono-latin-500.woff2
e07fd1167c2aaaa6fb965dd66e1e73b13c9c95b76b2d648b6e938780f30b37af  src/static/fonts/brand/licenses/plus-jakarta-sans-OFL.txt
89ad2c4f66dd29127527493e729c31e731f111cf10faf5774c3db9275ed0c22c  src/static/fonts/brand/licenses/source-sans-3-OFL.txt
7e6b2818edbd8f6a01ae80641cc8f16a51080d08fb4e532be3a0b6f74adb07da  src/static/fonts/brand/licenses/ibm-plex-mono-OFL.txt
EOF

echo "  four WOFF2 files and three OFL licences match their pinned hashes"
