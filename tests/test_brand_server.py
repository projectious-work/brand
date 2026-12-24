"""Conformance of the MCP server over stdio, with the SDK client.

Set UPDATE_FIXTURES=1 to rewrite the golden files after a reviewed change.
"""

from __future__ import annotations

import asyncio
import json
import os
import subprocess
import sys
from collections.abc import Awaitable, Callable, Sequence
from pathlib import Path
from typing import Any

import pytest
from brand_contract import MAX_TEXT_LENGTH, BrandContract
from mcp import Client, MCPError, StdioServerParameters
from mcp.types import TextContent, TextResourceContents
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests/fixtures/mcp"
SERVER = str(ROOT / "mcp/brand_server.py")
VERSION = BrandContract(ROOT).version
# The current protocol revision and the previous one.
MODES = ("auto", "legacy")


def run(use: Callable[[Client], Awaitable[None]], mode: Any = "auto") -> None:  # noqa: ANN401
    """Start the server as a client does and run one conversation with it."""

    async def session() -> None:
        parameters = StdioServerParameters(command=sys.executable, args=[SERVER])
        async with Client(parameters, mode=mode, read_timeout_seconds=20) as client:
            await use(client)

    asyncio.run(session())


def golden(name: str, entries: Sequence[BaseModel]) -> None:
    listed = [
        entry.model_dump(mode="json", by_alias=True, exclude_none=True)
        for entry in entries
    ]
    path = FIXTURES / name
    text = json.dumps(listed, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    text = text.replace(f"brand://{VERSION}/", "brand://VERSION/")
    if os.environ.get("UPDATE_FIXTURES"):
        path.write_text(text, encoding="utf-8")
    assert path.read_text(encoding="utf-8") == text


@pytest.mark.parametrize("mode", MODES)
def test_lists_match_the_golden_files(mode: str) -> None:
    async def use(client: Client) -> None:
        tools = (await client.list_tools()).tools
        resources = (await client.list_resources()).resources
        golden("tools.json", tools)
        golden("resources.json", resources)

    run(use, mode)


@pytest.mark.parametrize("mode", MODES)
def test_every_tool_answers_valid_and_invalid_input(mode: str) -> None:
    valid: dict[str, dict[str, Any]] = {
        "brand_lookup_token": {"name": "--color-accent"},
        "brand_list_resources": {"kind": "download"},
        "brand_lookup_term": {"term": "agent-first"},
        "brand_check_text": {"text": "We run what we recommend."},
    }
    invalid: dict[str, dict[str, Any]] = {
        "brand_lookup_token": {},
        "brand_list_resources": {"kind": "secret"},
        "brand_lookup_term": {"term": ""},
        "brand_check_text": {"text": "a" * (MAX_TEXT_LENGTH + 1)},
    }

    async def use(client: Client) -> None:
        names = {tool.name for tool in (await client.list_tools()).tools}
        assert names == set(valid) == set(invalid)
        for name, arguments in valid.items():
            result = await client.call_tool(name, arguments)
            assert not result.is_error, name
            assert result.structured_content, name
            assert isinstance(result.content[0], TextContent)
            unknown = await client.call_tool(name, {**arguments, "path": "/etc"})
            assert unknown.is_error, name
        for name, arguments in invalid.items():
            assert (await client.call_tool(name, arguments)).is_error, name

    run(use, mode)


def test_resources_are_readable_and_bounded() -> None:
    async def use(client: Client) -> None:
        content = (await client.read_resource(f"brand://{VERSION}/identity")).contents[
            0
        ]
        assert isinstance(content, TextResourceContents)
        assert "Redesigning work" in content.text
        for uri in (
            "brand://v0.0.0/identity",
            f"brand://{VERSION}/../../.env",
            "file:///etc/passwd",
        ):
            with pytest.raises(MCPError):
                await client.read_resource(uri)

    run(use)


def test_stdout_carries_protocol_messages_only() -> None:
    request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2025-11-25",
            "capabilities": {},
            "clientInfo": {"name": "test", "version": "0"},
        },
    }
    done = subprocess.run(  # noqa: S603 - fixed command, no outside input
        [sys.executable, SERVER],
        input=json.dumps(request) + "\nnot json\n",
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    messages = [json.loads(line) for line in done.stdout.splitlines()]
    assert messages[0]["result"]["serverInfo"]["version"] == VERSION
    assert all(message["jsonrpc"] == "2.0" for message in messages)
