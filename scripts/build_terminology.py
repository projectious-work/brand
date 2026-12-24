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
from pathlib import Path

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
    lines = [headers, tuple("---" for _ in headers), *rows]
    return "\n".join(
        "| " + " | ".join(cell.replace("|", "\\|") for cell in line) + " |"
        for line in lines
    )


def quoted(terms: list[str]) -> str:
    return ", ".join(f"*{term}*" for term in terms)


def sections(terminology: dict) -> dict[str, str]:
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


def render(page: str, terminology: dict) -> str:
    for name, content in sections(terminology).items():
        pattern = re.compile(
            rf"(<!-- generated:{name} -->\n).*?(<!-- /generated:{name} -->)", re.DOTALL
        )
        page, count = pattern.subn(
            lambda match: f"{match.group(1)}\n{content}\n\n{match.group(2)}", page
        )
        if count != 1:
            raise SystemExit(f"{PAGE.name} needs exactly one generated:{name} block")
    return page


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    terminology = yaml.safe_load((ROOT / "src/data/brand.yaml").read_text())["terminology"]
    current = PAGE.read_text()
    expected = render(current, terminology)
    if args.check:
        if current != expected:
            raise SystemExit(
                "docs/terminology is stale; run uv run --script scripts/build_terminology.py"
            )
        print("  terminology page matches src/data/brand.yaml")
        return
    PAGE.write_text(expected)
    print(f"Wrote {PAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
