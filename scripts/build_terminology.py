#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6,<7"]
# ///
"""Write the term tables on docs/terminology from src/data/brand.yaml.

The tables are Markdown in the page itself, not a shortcode, so the clean
Markdown output, llms-full.txt, and the MCP resource contain the terms.
"""

from __future__ import annotations

import argparse
import re
from functools import partial
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "src/content/docs/terminology.md"
CATEGORIES = {
    "hype": "Hype",
    "inaccuracy": "Inaccuracy",
    "legal": "Legal risk",
    "tone": "Tone",
}


def table(headers: tuple[str, ...], rows: list[tuple[str, ...]]) -> str:
    """Render a Markdown table."""
    lines = [headers, tuple("---" for _ in headers), *rows]
    return "\n".join(
        "| " + " | ".join(cell.replace("|", "\\|") for cell in line) + " |"
        for line in lines
    )


def quoted(terms: list[str]) -> str:
    """List terms in italics."""
    return ", ".join(f"*{term}*" for term in terms)


def sections(terminology: dict[str, Any]) -> dict[str, str]:
    """Render the three tables of the page."""
    return {
        "preferred": table(
            ("Write", "Not", "Reason"),
            [
                (f"**{item['term']}**", quoted(item["replaces"]), item["reason"])
                for item in terminology["preferred"]
            ],
        ),
        "banned": table(
            ("Never write", "Why", "Instead"),
            [
                (
                    quoted([item["term"], *item["variants"]]),
                    f"{CATEGORIES[item['category']]}. {item['reason']}",
                    item["instead"]
                    + (f" Exception: {item['unless']}" if "unless" in item else ""),
                )
                for item in terminology["banned"]
            ],
        ),
        "glossary": table(
            ("Term", "Definition"),
            [
                (f"**{item['term']}**", item["definition"])
                for item in terminology["glossary"]
            ],
        ),
    }


def fill(content: str, block: re.Match[str]) -> str:
    """Put new content between the two markers of a block."""
    return f"{block[1]}\n{content}\n\n{block[2]}"


def render(page: str, terminology: dict[str, Any]) -> str:
    """Replace every generated block of the page."""
    for name, content in sections(terminology).items():
        pattern = re.compile(
            rf"(<!-- generated:{name} -->\n).*?(<!-- /generated:{name} -->)", re.DOTALL
        )
        page, count = pattern.subn(partial(fill, content), page)
        if count != 1:
            raise SystemExit(f"{PAGE.name} needs exactly one generated:{name} block")
    return page


def main() -> None:
    """Update the page, or check that it is current."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    terminology = yaml.safe_load((ROOT / "src/data/brand.yaml").read_text())[
        "terminology"
    ]
    current = PAGE.read_text()
    expected = render(current, terminology)
    if args.check:
        if current != expected:
            raise SystemExit(
                "docs/terminology is stale; run "
                "uv run --script scripts/build_terminology.py"
            )
        count = sum(
            len(part) for part in terminology.values() if isinstance(part, list)
        )
        print(f"  terminology page matches {count} entries in src/data/brand.yaml")
        return
    PAGE.write_text(expected)
    print(f"Wrote {PAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
