#!/usr/bin/env python3
"""Check the licences of the installed packages against the company table.

    uv run --with-requirements <file> python scripts/check_licences.py

It reads the metadata of every package in the running environment. A weak copyleft
licence needs a recorded review in REVIEWED; every other licence outside the
permissive row fails, and so does a missing one.
"""

from __future__ import annotations

import re
import sys
from importlib.metadata import Distribution, distributions

PERMISSIVE = {
    "0BSD",
    "Apache-2.0",
    "BSD-2-Clause",
    "BSD-3-Clause",
    "BSL-1.0",
    "CC0-1.0",
    "ISC",
    "MIT",
    "PSF-2.0",
    "Unicode-3.0",
    "Zlib",
}
# Older packages name the licence only in a classifier or in free text.
ALIASES = {
    "Apache Software License": "Apache-2.0",
    "BSD": "BSD-3-Clause",
    "BSD License": "BSD-3-Clause",
    "ISC License (ISCL)": "ISC",
    "MIT License": "MIT",
    "Mozilla Public License 2.0 (MPL 2.0)": "MPL-2.0",
    "Python Software Foundation License": "PSF-2.0",
}
# package: (licence, review)
REVIEWED = {
    "cffi": ("MIT-0", "permissive: MIT without the notice requirement"),
    "hypothesis": ("MPL-2.0", "test tool, unmodified, not distributed"),
    "pathspec": ("MPL-2.0", "used by mypy, unmodified, not distributed"),
}


def licence_of(package: Distribution) -> str:
    """Return the SPDX expression of a package, or an empty string."""
    meta = package.metadata
    if expression := meta.get("License-Expression"):
        return expression
    for classifier in meta.get_all("Classifier") or []:
        if classifier.startswith("License :: "):
            name = classifier.rsplit(" :: ", 1)[-1]
            if name != "OSI Approved":
                return ALIASES.get(name, name)
    text = (meta.get("License") or "").strip()
    return ALIASES.get(text, text) if "\n" not in text else ""


def is_permissive(expression: str) -> bool:
    """Accept an expression when one OR branch has only permissive licences."""
    return any(
        all(part.strip("() ") in PERMISSIVE for part in re.split(r"\s+AND\s+", branch))
        for branch in re.split(r"\s+OR\s+", expression)
    )


def main() -> int:
    """Report every package whose licence is not allowed."""
    packages = {p.metadata["Name"]: licence_of(p) for p in distributions()}
    failed = 0
    for name, licence in sorted(packages.items(), key=lambda item: item[0].lower()):
        reviewed = REVIEWED.get(name)
        if is_permissive(licence) or (reviewed and reviewed[0] == licence):
            continue
        failed += 1
        print(f"{name}: {licence or 'no licence found'}", file=sys.stderr)
    passed = len(packages) - failed
    print(f"  {passed} of {len(packages)} packages have an allowed licence")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
