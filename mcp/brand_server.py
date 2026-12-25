#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["mcp==2.4.1"]
#
# [tool.uv]
# exclude-newer = "2026-12-24T14:00:00Z" # see pyproject.toml
# ///
"""Read-only MCP server for the released projectious.work brand contract.

This file only connects the contract in brand_contract.py to MCP. Standard output
carries protocol messages only.
"""

from __future__ import annotations

import inspect
from collections.abc import Callable
from pathlib import Path
from typing import Annotated

from brand_contract import (
    BrandContract,
    ContractError,
    ResourceEntry,
    ResourceKind,
    TermAnswer,
    TextCheck,
    TokenAnswer,
)
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.mcpserver.resources import FunctionResource
from mcp.server.mcpserver.tools import Tool
from mcp.types import ToolAnnotations
from pydantic import Field

contract = BrandContract(Path(__file__).resolve().parents[1])

READ_ONLY = ToolAnnotations(
    read_only_hint=True,
    destructive_hint=False,
    idempotent_hint=True,
    open_world_hint=False,
)


def brand_lookup_token(
    name: Annotated[
        str,
        Field(
            description="Exact CSS custom property name with its two dashes, "
            "for example --color-bg-navy.",
            max_length=200,
        ),
    ],
) -> TokenAnswer:
    """Return the released value, role, and appearance of one design token.

    Use it before you write a brand colour, size, or font into code, and to check
    whether a token name exists. For an unknown name, found is false and up to 5
    similar names follow. Do not use it to browse all tokens: read the resource
    tokens-json instead.

    Example: {"name": "--focus-ring-strong-navy"}
    """
    return contract.lookup_token(name)


def brand_list_resources(
    kind: Annotated[
        ResourceKind | None,
        Field(
            description="Return only this kind: normative (rules), download "
            "(generated files), or example. Leave it out for all kinds."
        ),
    ] = None,
) -> list[ResourceEntry]:
    """List the public documents and downloads of the brand with their URIs.

    Use it to find the document for a question about logos, typography, licences,
    or provenance, then read the returned URI as an MCP resource. The list is
    complete and has fewer than 50 entries. Do not use it for a single value: use
    brand_lookup_token instead.

    Example: {"kind": "download"}
    """
    return contract.list_resources(kind)


def brand_lookup_term(
    term: Annotated[
        str,
        Field(
            description="One word or phrase in English, for example agent-first.",
            min_length=1,
            max_length=200,
        ),
    ],
) -> TermAnswer:
    """Return the brand's definition of one term and whether you may use it.

    The status is preferred, replaced, banned, defined, or unknown; write_instead
    gives the replacement. Use it for a single word. For a whole draft, use
    brand_check_text instead. Returns one entry.

    Example: {"term": "AI-powered"}
    """
    return contract.lookup_term(term)


def brand_check_text(
    text: Annotated[
        str,
        Field(
            description="The draft as plain text or Markdown, "
            "at most 100,000 characters."
        ),
    ],
) -> TextCheck:
    """Find words in a draft that the brand replaces or bans.

    Use it before you publish text for projectious.work. Each finding has the line,
    the column, the reason, and the replacement. At most 100 findings are returned;
    total counts all of them, so fix those and check again when truncated is true.
    It compares words, not meaning: quotations and code can stay. It does not check
    grammar or tone: read the resource identity for the voice.

    Example: {"text": "Our AI-powered platform"}
    """
    try:
        return contract.check_text(text)
    except ContractError as error:
        raise ToolError(str(error)) from error


def _strict_tool(function: Callable[..., object]) -> Tool:
    """Build a tool that rejects unknown arguments.

    The SDK ignores them and leaves additionalProperties out of the schema, so a
    misspelled optional argument would silently change the result.
    """
    tool = Tool.from_function(
        function, description=inspect.getdoc(function), annotations=READ_ONLY
    )
    tool.fn_metadata.arg_model.model_config["extra"] = "forbid"
    tool.fn_metadata.arg_model.model_rebuild(force=True)
    tool.parameters["additionalProperties"] = False
    return tool


def _resource(entry: ResourceEntry) -> FunctionResource:
    return FunctionResource(
        uri=entry.uri,
        name=entry.id,
        mime_type=contract.mime_type(entry.id),
        fn=lambda: contract.read_resource(contract.version, entry.id),
    )


server = MCPServer(
    "projectious-work-brand",
    version=contract.version,
    log_level="WARNING",
    tools=[
        _strict_tool(function)
        for function in (
            brand_lookup_token,
            brand_list_resources,
            brand_lookup_term,
            brand_check_text,
        )
    ],
    resources=[_resource(entry) for entry in contract.list_resources()],
)


if __name__ == "__main__":
    server.run(transport="stdio")
