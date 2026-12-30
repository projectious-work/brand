#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6,<7"]
# ///
"""Check structured tokens, specimen SCSS, and public downloads for drift."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml
from build_tokens import css, declarations, tailwind, token_json

ROOT = Path(__file__).resolve().parents[1]
brand = yaml.safe_load((ROOT / "src/data/brand.yaml").read_text())
scss = (ROOT / "src/assets/scss/_scales.scss").read_text()
scss_values = {
    name: value.lower()
    for name, value in re.findall(
        r"^\$([a-z0-9-]+):\s*(#[0-9a-fA-F]{6})", scss, re.MULTILINE
    )
}
problems: list[str] = []


def check(name: str, expected: str, where: str) -> None:
    """Compare one SCSS variable with the value in brand.yaml."""
    actual = scss_values.get(name)
    if actual is not None and actual != expected.lower():
        problems.append(f"{where}: brand.yaml has {expected}, ${name} is {actual}")


for scale in ("midnight", "orange", "slate"):
    for index, value in enumerate(brand["scales"][scale]["light"], 1):
        check(f"{scale}-{index}", value, f"scales.{scale}.light[{index}]")
    for index, value in enumerate(brand["scales"][scale]["dark"], 1):
        check(f"{scale}-dark-{index}", value, f"scales.{scale}.dark[{index}]")

site_tokens = (ROOT / "src/assets/scss/_tokens.scss").read_text()
for item in brand["elevation"]:
    if "dark" in item:
        found = re.findall(rf"--pj-{item['name']}: (.+);", site_tokens)
        if found != [item["value"], item["dark"]]:
            problems.append(f"elevation.{item['name']}: _tokens.scss has {found}")

dark_text_names = {
    "--color-text-secondary": "text-secondary-dark",
    "--color-text-muted": "text-secondary-dark",
    "--color-text-link": "text-link-dark",
    "--color-text-accent": "text-accent-dark",
}
for item in brand["surfaces"]:
    if name := dark_text_names.get(item["token"]):
        for appearance in ("navy", "deep"):
            check(name, item[appearance], f"surfaces.{item['token']}.{appearance}")

semantic_names = {
    "Success": {
        "lightSolid": "success",
        "lightOnTint": "success-fg",
        "darkSolid": "success-dark",
        "darkOnTint": "success-fg-dark",
    },
    "Warning": {
        "lightSolid": "warning",
        "lightOnTint": "warning-fg",
        "darkSolid": "warning-dark",
        "darkOnTint": "warning-fg-dark",
    },
    "Danger": {
        "lightSolid": "danger",
        "lightOnTint": "danger-fg",
        "darkSolid": "danger-dark",
        "darkOnTint": "danger-fg-dark",
    },
    "Info": {"darkOnTint": "text-link-dark"},
}
for item in brand["semantic"]:
    for field, name in semantic_names.get(item["role"], {}).items():
        check(name, item[field], f"semantic.{item['role']}.{field}")

for name, navy, dark in (
    (f"scales.midnight.navy[{index}]", *pair)
    for index, pair in enumerate(
        zip(
            brand["scales"]["midnight"]["navy"],
            brand["scales"]["midnight"]["dark"],
            strict=True,
        ),
        1,
    )
    if index > 5
):
    if navy != dark:
        problems.append(
            f"{name}: navy shares steps 6-12 with dark, but {navy} is not {dark}"
        )


def luminance(color: str) -> float:
    """Return the WCAG relative luminance of a `#rrggbb` colour."""
    channels = (int(color[i : i + 2], 16) / 255 for i in (1, 3, 5))
    red, green, blue = (
        c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels
    )
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(first: str, second: str) -> float:
    """Return the WCAG contrast ratio of two `#rrggbb` colours."""
    high, low = sorted((luminance(first), luminance(second)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def check_contrast(
    where: str, first: str, second: str, stated: str, floor: float
) -> None:
    """The documented ratio is the measured one, and it clears the floor."""
    ratio = contrast(first, second)
    if f"{ratio:.2f}:1" != stated:
        problems.append(f"{where}: brand.yaml states {stated}, measured {ratio:.2f}:1")
    if ratio < floor:
        problems.append(f"{where}: {ratio:.2f}:1 is below {floor}:1")


surfaces = {item["token"]: item for item in brand["surfaces"]}
page = surfaces["--color-bg"]


def check_elevations(where: str, appearance: str, color: str) -> None:
    """Text sits on cards, popovers, and dialogs as well as on the page."""
    levels = brand["elevationAppearances"][appearance]["surfaces"]
    for level, surface in enumerate(levels):
        ratio = contrast(color, surface)
        if ratio < 4.5:
            problems.append(
                f"{where}.{appearance}: {ratio:.2f}:1 on elevation {level} "
                "is below 4.5:1"
            )


for token, text in surfaces.items():
    if not token.startswith("--color-text-"):
        continue
    light_ratio, dark_ratio = text["contrast"].split(" / ")
    check_contrast(f"{token}.light", text["light"], page["light"], light_ratio, 4.5)
    check_contrast(f"{token}.deep", text["deep"], page["deep"], dark_ratio, 4.5)
    for appearance in ("light", "navy", "deep"):
        check_elevations(token, appearance, text[appearance])

strong = surfaces["--border-strong"]
light_ratio, dark_ratio = strong["contrast"].split(" / ")
check_contrast("--border-strong.light", strong["light"], page["light"], light_ratio, 3)
check_contrast("--border-strong.deep", strong["deep"], page["deep"], dark_ratio, 3)

for appearance in ("light", "navy", "deep"):
    grounds = (page[appearance], surfaces["--color-surface"][appearance])
    marks = {"--border-strong": strong[appearance]}
    for item in brand["charts"]:
        series = item[appearance]
        marks[item["token"]] = series["color"]
        weakest = min(grounds, key=lambda ground: contrast(series["color"], ground))
        check_contrast(
            f"{item['token']}.{appearance}",
            series["color"],
            weakest,
            series["contrast"],
            3,
        )
    for token, color in marks.items():
        for ground in grounds:
            if contrast(color, ground) < 3:
                problems.append(f"{token}.{appearance}: below 3:1 on {ground}")

for item in brand["semantic"]:
    where = f"semantic.{item['role']}"
    for mode, appearances in (("light", ("light",)), ("dark", ("navy", "deep"))):
        color = item[f"{mode}OnTint"]
        check_contrast(
            f"{where}.{mode}", color, item[f"{mode}Tint"], item[f"{mode}Contrast"], 4.5
        )
        for appearance in appearances:
            check_elevations(where, appearance, color)

for item in brand["semantic"]:
    for mode in ("light", "dark"):
        check_contrast(
            f"semantic.{item['role']}.{mode}OnSolid",
            item[f"{mode}OnSolid"],
            item[f"{mode}Solid"],
            item[f"{mode}OnSolidContrast"],
            item.get(f"{mode}OnSolidFloor", 4.5),
        )

panel = brand["syntaxScopes"]["surface"]
for item in (*brand["syntax"], *brand["syntaxScopes"]["roles"]):
    name = item.get("css") or f"syntaxScopes.{item['role']}"
    check_contrast(name, item["hex"], panel, item["contrast"], 4.5)
if {item["hex"] for item in brand["syntax"]} != {
    item["hex"] for item in brand["syntaxScopes"]["roles"]
}:
    problems.append("syntax and syntaxScopes: the colours differ")

for appearance in ("light", "navy", "deep"):
    for item in brand["tags"]:
        pair = item[appearance]
        check_contrast(
            f"tags.{item['role']}.{appearance}",
            pair["text"],
            pair["bg"],
            pair["contrast"],
            4.5,
        )
    ring = brand["focusRing"][appearance]
    check_contrast(
        f"focusRing.{appearance}", ring["color"], page[appearance], ring["contrast"], 3
    )

if problems:
    print(
        "brand.yaml disagrees with _scales.scss or its own measurements:",
        file=sys.stderr,
    )
    for problem in problems:
        print(f"  {problem}", file=sys.stderr)
    raise SystemExit(1)

print(f"  brand.yaml matches _scales.scss ({len(scss_values)} SCSS values checked)")

generated = {
    "variables.css": css(brand),
    "tokens.json": token_json(brand),
    "tailwind.config.js": tailwind(brand),
}
for name, expected in generated.items():
    path = ROOT / "src/static/downloads/tokens" / name
    if not path.exists() or path.read_text() != expected:
        problems.append(
            f"{path.relative_to(ROOT)} is stale; run "
            "uv run --script scripts/build_tokens.py"
        )

exported = css(brand)
head, *rest = re.split(r"(?m)^(?=@media|\[data-theme)", exported)
root = declarations([head])
blocks = {text.split(" {")[0]: declarations([text]) for text in rest}
system_dark = blocks["@media (prefers-color-scheme: dark)"]
explicit_dark = blocks['[data-theme="dark"]']
explicit_light = blocks.get('[data-theme="light"]', {})
if explicit_dark != system_dark:
    problems.append("variables.css: explicit dark differs from the system's dark")
if explicit_light != {name: root.get(name) for name in system_dark}:
    problems.append("variables.css: explicit light does not undo the system's dark")
problems.extend(
    f"variables.css: {name}: none voids a combined box-shadow"
    for name, value in root.items()
    if name.startswith("--rim-") and value == "none"
)

# The guide may name only custom properties that a download exports. A trailing `-`
# comes from a pattern such as `--color-text-*`, and `N` stands for a level.
downloads = ROOT / "src/static/downloads"
app = "".join(path.read_text() for path in (downloads / "app").glob("*.css"))
known = {*declarations([exported, app])}
# Class modifiers of the App system and a command-line option in an example.
options = {"--block", "--danger", "--ghost", "--secondary", "--legacy-gate"}
guide = sorted((ROOT / "src/content/docs").rglob("*.md"))
for path in guide:
    named = re.findall(r"(?:var\(|`)(--[a-z][\w-]*)(?=[`*,)])", path.read_text())
    for name in sorted({*named} - options):
        stem = re.sub(r"N$", "", name)
        if name in known or name.startswith("--pj-"):
            continue
        if stem.endswith("-") and any(other.startswith(stem) for other in known):
            continue
        problems.append(f"{path.relative_to(ROOT)}: no download exports {name}")

if problems:
    print("\n".join(problems), file=sys.stderr)
    raise SystemExit(1)

print("  public token downloads match src/data/brand.yaml")
print(f"  the guide names only exported tokens ({len(guide)} pages checked)")
