#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${ROOT_DIR}"

if rg -n 'fonts\.(googleapis|gstatic)\.com' \
  README.md CONTRIBUTING.md scripts src; then
  echo "Remote Google Fonts dependency found in shipped material." >&2
  exit 1
fi

# Every font is the complete, unchanged file of its publisher. Do not replace one with a subset:
# Source Sans 3 and IBM Plex Mono have reserved font names that a modified file may not carry.
sha256sum --check <<'EOF'
49c62cf1fb70f225ea113361f0134a48858c3a7d0175173aa3e38a0c6c8539d2  src/static/fonts/brand/plus-jakarta-sans-latin-variable.woff2
5f16566f7a40d39b339ad26be151fa5a1ab1f0c2574c7a2e619765584a1acbd8  src/static/fonts/brand/source-sans-3-latin-variable.woff2
ba204497f16b6d334cee9d1e963a831b73e3a56e1d6300a8489d18df7214b350  src/static/fonts/brand/ibm-plex-mono-latin-400.woff2
33faf307fa6031fb4062276d7320a6d632de890cbb347576fd80cfa01077bc25  src/static/fonts/brand/ibm-plex-mono-latin-500.woff2
995c7199cab65954f545996326755daee7b63cc6b42b06c13da1f9502ab08a99  src/static/fonts/brand/licenses/plus-jakarta-sans-OFL.txt
89ad2c4f66dd29127527493e729c31e731f111cf10faf5774c3db9275ed0c22c  src/static/fonts/brand/licenses/source-sans-3-OFL.txt
7e6b2818edbd8f6a01ae80641cc8f16a51080d08fb4e532be3a0b6f74adb07da  src/static/fonts/brand/licenses/ibm-plex-mono-OFL.txt
EOF

echo "  4 pinned WOFF2 files and 3 OFL licences match their hashes"
