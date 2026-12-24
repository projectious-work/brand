#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp[cli]>=1.13,<2"]
# ///
from __future__ import annotations

import asyncio
import json
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads(
    (ROOT / "src/static/downloads/brand-manifest.json").read_text()
)


async def main() -> None:
    params = StdioServerParameters(
        command="uv",
        args=["run", "--script", str(ROOT / "mcp/brand_server.py")],
        cwd=str(ROOT),
    )
    async with stdio_client(params) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()

            async def call(tool: str, **arguments: str) -> dict:
                result = await session.call_tool(tool, arguments)
                assert not result.isError, result
                return json.loads(result.content[0].text)

            templates = await session.list_resource_templates()
            assert templates.resourceTemplates
            tools = await session.list_tools()
            names = {tool.name for tool in tools.tools}
            expected = {
                "lookup_token",
                "explain_token_role",
                "discover_assets",
                "lookup_provenance",
                "validate_token_reference",
                "lookup_term",
                "check_text",
            }
            assert names == expected, names
            result = await session.call_tool(
                "lookup_token",
                {"name": "--color-accent", "version": MANIFEST["version"]},
            )
            assert not result.isError
            invalid = await session.call_tool(
                "validate_token_reference",
                {"reference": "../../.env", "version": MANIFEST["version"]},
            )
            assert not invalid.isError
            ring = await call("lookup_token", name="--focus-ring-strong-navy")
            assert ring["value"] == "#c5daf0", ring

            glossary = await call("lookup_term", term="Agent-First")
            assert glossary["definition"] and glossary["preferred"], glossary
            assert not (await call("lookup_term", term="nonsense"))["known"]

            draft = (
                "Projectious.work builds AI-powered tools.\n"
                "Our cutting\nedge platform is SEAMLESS, for people at\n"
                "projectious.work who are agent-first and unleashed-ish."
            )
            findings = (await call("check_text", text=draft))["findings"]
            assert [(item["found"], item["line"]) for item in findings] == [
                ("Projectious.work", 1),
                ("AI-powered", 1),
                ("cutting\nedge", 2),
                ("SEAMLESS", 3),
            ], findings
            assert findings[0]["instead"] == "projectious.work"
            assert (await call("check_text", text="We run what we recommend."))["clean"]
            too_long = await session.call_tool("check_text", {"text": "a" * 100_001})
            assert too_long.isError

            resource = await session.read_resource(
                f"brand://{MANIFEST['version']}/identity"
            )
            assert resource.contents


if __name__ == "__main__":
    asyncio.run(main())
