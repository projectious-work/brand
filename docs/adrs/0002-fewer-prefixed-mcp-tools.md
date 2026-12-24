# 2. Fewer MCP tools with a prefix

- Status: accepted
- Date: 2026-12-24

## Context

The MCP server had seven tools with general names such as `lookup_token`. Clients
load every tool description into each conversation, and an agent often has several
servers connected, so a general name can clash. Three tools only returned part of
the answer of another one. The company standard for agent interfaces asks for a
product prefix, few tools, strict input, and a core that does not depend on MCP.

## Decision

- Four tools remain: `brand_lookup_token`, `brand_list_resources`,
  `brand_lookup_term`, and `brand_check_text`.
- The old names are removed without aliases. An alias would keep the clash and
  cost context in every conversation.
- `mcp/brand_contract.py` holds all rules and does not import MCP.
  `mcp/brand_server.py` only translates.
- The SDK is pinned to 2.4.1, and `brand_server.py.lock` pins everything below it.
- The server checks arguments itself, because this SDK version ignores unknown
  ones.

## Consequences

- Renaming tools breaks a consumer who followed the documentation, so the next
  release is a major version. The changelog has the table of old and new names.
- The interface is compared with reviewed files in `tests/fixtures/mcp/`. A change
  is visible in the pull request.
- Python 3.11 is the oldest supported version.
