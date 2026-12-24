#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write the MCP tool reference on docs/ai from the tool definitions.

The source is tests/fixtures/mcp/tools.json, which the conformance test compares with
the running server.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "src/content/docs/ai/index.md"
TOOLS = ROOT / "tests/fixtures/mcp/tools.json"
BLOCK = re.compile(
    r"(<!-- generated:mcp-tools -->\n).*?(<!-- /generated:mcp-tools -->)", re.DOTALL
)


def section(tool: dict[str, Any]) -> str:
    """Render one tool: the description, its parameters, and the example."""
    *paragraphs, example = tool["description"].split("\n\n")
    schema = tool["inputSchema"]
    required = schema.get("required", [])
    rows = [
        f"| `{name}` | {'yes' if name in required else 'no'} | {field['description']} |"
        for name, field in schema["properties"].items()
    ]
    return "\n".join(
        (
            f"#### `{tool['name']}`",
            "",
            "\n\n".join(paragraphs),
            "",
            "| Parameter | Required | Meaning |",
            "|---|---|---|",
            *rows,
            "",
            "```json",
            example.removeprefix("Example: "),
            "```",
            "",
        )
    )


def main() -> None:
    """Update the page, or check that it is current."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    tools = json.loads(TOOLS.read_text(encoding="utf-8"))
    content = "\n".join(section(tool) for tool in tools)
    current = PAGE.read_text(encoding="utf-8")
    expected, count = BLOCK.subn(lambda m: f"{m[1]}\n{content}\n{m[2]}", current)
    if count != 1:
        raise SystemExit("docs/ai needs exactly one generated:mcp-tools block")
    if check:
        if current != expected:
            raise SystemExit(
                "the MCP tool reference is stale; run "
                "uv run --script scripts/build_mcp_reference.py"
            )
        print(f"  MCP tool reference matches {len(tools)} tools")
        return
    PAGE.write_text(expected, encoding="utf-8")
    print(f"Wrote {PAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
