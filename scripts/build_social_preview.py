#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = ["playwright>=1.50,<2", "pyyaml>=6,<7"]
# ///
"""Draw the social preview image of a repository from the shared template.

Every repository of projectious.work can use it; the guide is
src/content/docs/collateral/social.md. Without arguments it draws the image of
this repository.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import tempfile
from pathlib import Path
from typing import Any

import yaml
from build_tokens import token_json
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "src/static/fonts/brand"
MARK = ROOT / "src/layouts/shortcodes/mark.html"
OUT = ROOT / "src/static/downloads/social-preview/brand.png"
TITLE = "Brand &\nDesign System"
TEXT = "Colour · Type · Logo · Tokens"

# The size GitHub recommends, and the largest file it accepts.
WIDTH, HEIGHT = 1280, 640
MAX_BYTES = 1_000_000
# Longer titles are cut off by most platforms.
MAX_TITLE = 60

PAGE = """<!doctype html><meta charset="utf-8"><style>
@font-face { font-family: Head; font-weight: 200 800;
  src: url("@FONTS@/plus-jakarta-sans-latin-variable.woff2"); }
@font-face { font-family: Body; font-weight: 200 900;
  src: url("@FONTS@/source-sans-3-latin-variable.woff2"); }
* { box-sizing: border-box; margin: 0; }
body { width: 1280px; height: 640px; position: relative; overflow: hidden;
  background: @GROUND@; color: @INK@; }
svg { display: block; }
.projectious-mark__shell { fill: @SHELL@; }
.projectious-mark__cut { fill: @GROUND@; }
.projectious-mark__bud { fill: @ACCENT@; }
.glow { position: absolute; right: -140px; top: -180px; width: 640px;
  height: 640px; border-radius: 50%; opacity: .2;
  background: radial-gradient(circle, @ACCENT@, transparent 70%); }
.watermark { position: absolute; right: 56px; bottom: 56px; width: 400px;
  opacity: .15; }
.watermark .projectious-mark__bud { fill: @SHELL@; }
.lockup { position: absolute; left: 80px; top: 80px; display: flex;
  align-items: center; gap: 18px; font: 700 40px/1.05 Head;
  letter-spacing: -.6px; }
.lockup svg { width: 80px; }
.lockup small { display: block; font-size: 26px; color: @ACCENT@; }
main { position: absolute; left: 80px; bottom: 80px; width: 760px; }
h1 { font: 800 96px/1.08 Head; letter-spacing: -.02em; white-space: pre-line; }
p { font: 400 34px/1.3 Body; margin-top: 28px; text-wrap: balance; }
</style><div class="glow"></div><div class="watermark">@MARK@</div>
<div class="lockup">@MARK@<div>projectious<small>· work</small></div></div>
<main><h1>@TITLE@</h1><p>projectious.work · @TEXT@</p></main>"""

# Shrink the title until no word is wider than the text column and the title and
# the text have at most two lines each. False if the smallest size is not enough.
FIT = """async () => {
  await document.fonts.ready;
  const lines = (e) =>
    Math.round(e.offsetHeight / parseFloat(getComputedStyle(e).lineHeight));
  const title = document.querySelector("h1"), text = document.querySelector("p");
  const fits = () => title.scrollWidth <= title.clientWidth && lines(title) <= 2;
  for (let size = 96; size > 56 && !fits(); )
    title.style.fontSize = `${size -= 4}px`;
  return fits() && text.scrollWidth <= text.clientWidth && lines(text) <= 2;
}"""


def page(title: str, text: str) -> str:
    """Fill the template with the brand values and the text of a repository."""
    brand = yaml.safe_load((ROOT / "src/data/brand.yaml").read_text())
    tokens: dict[str, Any] = json.loads(token_json(brand))
    paths = re.findall(r"<path[^>]*/>", MARK.read_text())
    values = {
        "FONTS": FONTS.as_uri(),
        "GROUND": tokens["surface"]["bg"]["navy"]["value"],
        "INK": tokens["surface"]["textPrimary"]["navy"]["value"],
        "ACCENT": tokens["color"]["accent"]["value"],
        "SHELL": "#6b8db2",  # the dark-surface mark, docs/logo/lockups.md
        "MARK": f'<svg viewBox="0 0 40 40">{"".join(paths)}</svg>',
        "TITLE": html.escape(title),
        "TEXT": html.escape(text),
    }
    # One pass, so that a title cannot contain a placeholder.
    return re.sub(r"@([A-Z]+)@", lambda match: values[match[1]], PAGE)


def draw(cards: list[tuple[str, str]]) -> list[bytes]:
    """Draw one PNG per title and text."""
    images = []
    with sync_playwright() as playwright, tempfile.TemporaryDirectory() as folder:
        browser = playwright.chromium.launch(
            executable_path=os.environ.get("PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH")
        )
        view = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT})
        # From a file, because a page without an address may not load the fonts.
        source = Path(folder) / "card.html"
        for title, text in cards:
            if len(title) > MAX_TITLE:
                raise SystemExit(f"title is longer than {MAX_TITLE} characters")
            source.write_text(page(title, text), encoding="utf-8")
            view.goto(source.as_uri())
            if not view.evaluate(FIT):
                raise SystemExit(f"text does not fit, shorten it: {title!r}, {text!r}")
            image = view.screenshot()
            if len(image) > MAX_BYTES:
                raise SystemExit(f"image is larger than {MAX_BYTES} bytes: {title!r}")
            images.append(image)
        browser.close()
    return images


def main() -> None:
    """Write one image, or check that the template still draws."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title", default=TITLE, help="name of the repository")
    parser.add_argument("--text", default=TEXT, help="what it is, in a few words")
    parser.add_argument("--output", type=Path, default=OUT, help="PNG file to write")
    parser.add_argument("--check", action="store_true", help="draw, write nothing")
    args = parser.parse_args()
    if args.check:
        # The pixels differ between Chromium versions, so this compares no image.
        long = ("brand-theme-hugo-vanilla", "A lean Hugo theme with the brand system")
        images = draw([(TITLE, TEXT), long])
        if not OUT.is_file():
            raise SystemExit(f"{OUT.relative_to(ROOT)} is missing")
        print(f"  social preview template draws {len(images)} preview images")
        return
    args.output.write_bytes(draw([(args.title, args.text)])[0])
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
