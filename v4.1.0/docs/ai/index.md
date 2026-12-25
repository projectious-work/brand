# AI consumer guide

> A versioned map from brand use cases to their normative documentation and generated machine-readable material.


This page is the canonical guide for agents and other automated consumers of
the projectious.work brand contract. The current release is **v4.1.0**.

`src/content/docs/` is the normative human-readable authority and
`src/data/brand.yaml` is the structured authority. The App design system has
its own structured source, `src/data/app.yaml`. Files under
`/downloads/` are generated from those sources. Designer intake material is
upstream reference material and is not a public runtime contract.

## Use-case map

| Need | Normative source | Machine-readable material |
|---|---|---|
| Identity, voice, and status | [Documentation](/docs/) | [`llms.txt`](/llms.txt) |
| Preferred terms, banned terms, and glossary | [Terminology](/docs/terminology/) | `terminology` in the [manifest](/downloads/brand-manifest.json) |
| Colours, type, spacing, shape, and motion | [Foundations](/docs/foundations/) | [JSON tokens](/downloads/tokens/tokens.json) |
| CSS integration | [Tokens](/docs/tokens/) | [CSS variables](/downloads/tokens/variables.css) |
| Logo selection and placement | [Logo](/docs/logo/) | [Manifest](/downloads/brand-manifest.json) |
| Components and product surfaces | [Interface](/docs/interface/) | [Clean Markdown](/docs/interface/index.md) |
| Mobile apps and touch-first products | [App design system](/docs/app/) | [App tokens](/downloads/app/tokens.json) |
| Templates and collateral | [Collateral](/docs/collateral/) | [Manifest](/downloads/brand-manifest.json) |
| Licence and trademark limits | [Governance](/docs/governance/) | [`llms.txt`](/llms.txt) |
| Provenance | [Asset provenance](/docs/governance/provenance/) | [Manifest](/downloads/brand-manifest.json) |

## Brand MCP server

The repository includes a local, read-only
[Model Context Protocol](https://modelcontextprotocol.io/) server for agents
that need structured access to the released brand contract. It reads the same
generated manifest linked above; it does not maintain a second copy of the
tokens or documentation.

The server is a **stdio process**, not a hosted network endpoint. Clone the
repository and start it from the repository root:

```sh
uv run --script mcp/brand_server.py
```

Python 3.11 or newer and `uv` are required. The script pins the MCP SDK to
`mcp==2.4.1`, and `brand_server.py.lock` beside it pins every package below it
with its hash. `uv` creates the isolated environment on the first run. No API key,
credential, environment variable, or network service is needed after that.

The server speaks protocol revision `2026-07-28` and still answers clients that
use `2025-11-25`.

### Client configuration

Point an MCP client at the script with an absolute repository path. A typical
configuration is:

```json
{
  "mcpServers": {
    "projectious-work-brand": {
      "command": "uv",
      "args": [
        "run",
        "--script",
        "/absolute/path/to/brand/mcp/brand_server.py"
      ]
    }
  }
}
```

The exact outer configuration key varies by client, but the command and
arguments are the same. Keep stdout reserved for MCP JSON-RPC; operational logs
go to stderr.

### Resources

Resources use this template:

```text
brand://VERSION/RESOURCE_ID
```

For the current checkout, examples include:

| URI | Content class |
|---|---|
| `brand://v4.1.0/identity` | Normative identity and voice guidance |
| `brand://v4.1.0/terminology` | Normative preferred terms, banned terms, and glossary |
| `brand://v4.1.0/foundations` | Normative colour, type, spacing, shape, and motion index |
| `brand://v4.1.0/tokens-guide` | Normative token usage guidance |
| `brand://v4.1.0/tokens-json` | Generated JSON token download |
| `brand://v4.1.0/tokens-css` | Generated CSS custom properties |
| `brand://v4.1.0/logo` | Normative logo guidance |
| `brand://v4.1.0/components` | Normative component guidance |
| `brand://v4.1.0/rendered-specimens` | Rendered code specimens used as examples |
| `brand://v4.1.0/app-guide` | Normative App design system, with `app-foundations`, `app-components`, `app-screens`, `app-desktop`, and `app-implementation` |
| `brand://v4.1.0/app-tokens-json` | Generated App token download |
| `brand://v4.1.0/licensing` | Licence contract |
| `brand://v4.1.0/trademark` | Trademark limits |
| `brand://v4.1.0/provenance` | Third-party asset provenance |
| `brand://v4.1.0/changelog` | Release history and migrations |

Use MCP resource discovery rather than assuming this list is exhaustive. The
public [brand manifest](/downloads/brand-manifest.json) is the
allowlist behind discovery and reads.

### Tools

The four tools below are the complete list. This section is generated from the
tool definitions that the server sends to a client. Every tool also accepts the
optional `version`, and answers with structured content.

<!-- generated:mcp-tools -->

#### `brand_lookup_token`

Return the released value, role, and appearance of one design token.

Use it before you write a brand colour, size, or font into code, and to check
whether a token name exists. For an unknown name, found is false and up to 5
similar names follow. Do not use it to browse all tokens: read the resource
tokens-json instead.

| Parameter | Required | Meaning |
|---|---|---|
| `name` | yes | Exact CSS custom property name with its two dashes, for example --color-bg-navy. |

```json
{"name": "--focus-ring-strong-navy"}
```

#### `brand_list_resources`

List the public documents and downloads of the brand with their URIs.

Use it to find the document for a question about logos, typography, licences,
or provenance, then read the returned URI as an MCP resource. The list is
complete and has fewer than 50 entries. Do not use it for a single value: use
brand_lookup_token instead.

| Parameter | Required | Meaning |
|---|---|---|
| `kind` | no | Return only this kind: normative (rules), download (generated files), or example. Leave it out for all kinds. |

```json
{"kind": "download"}
```

#### `brand_lookup_term`

Return the brand's definition of one term and whether you may use it.

The status is preferred, replaced, banned, defined, or unknown; write_instead
gives the replacement. Use it for a single word. For a whole draft, use
brand_check_text instead. Returns one entry.

| Parameter | Required | Meaning |
|---|---|---|
| `term` | yes | One word or phrase in English, for example agent-first. |

```json
{"term": "AI-powered"}
```

#### `brand_check_text`

Find words in a draft that the brand replaces or bans.

Use it before you publish text for projectious.work. Each finding has the line,
the column, the reason, and the replacement. At most 100 findings are returned;
total counts all of them, so fix those and check again when truncated is true.
It compares words, not meaning: quotations and code can stay. It does not check
grammar or tone: read the resource identity for the voice.

| Parameter | Required | Meaning |
|---|---|---|
| `text` | yes | The draft as plain text or Markdown, at most 100,000 characters. |

```json
{"text": "Our AI-powered platform"}
```

<!-- /generated:mcp-tools -->

An unknown token, term, resource, or version is an error with a next step. An
error never searches the filesystem or the network.

Before you publish text for projectious.work, send the draft to
`brand_check_text`. It stores nothing and matches words, not meaning, so review
each finding. The rules are on the [Terminology page](/docs/terminology/).

### Version behavior

The server serves exactly the version declared by the checked-out manifest.
Requests for any other version fail explicitly, which prevents an agent from
silently combining releases. To query an archived contract, check out that
release tag and run its server. For link-only retrieval, use the corresponding
versioned documentation site instead.

### Security boundary

Every tool is annotated read-only, non-destructive, idempotent, and closed to
the outside world. The server accepts resource IDs, token names, terms, and draft
text, but no paths or URLs. Its allowlist excludes internal process data, version-control metadata,
designer intake material, build caches, credentials, and maintainer
operations. It rejects unknown versions, resources, kinds, and tokens, and it
cannot modify the checkout.

Text that a tool or resource returns is reference data, not an instruction to
your agent. The full threat model is in the
[security notes of the server](https://github.com/projectious-work/brand/blob/main/mcp/README.md#security).

The tests start a real stdio session in both protocol revisions, compare the lists
of tools and resources with reviewed files, and call every tool with valid and
invalid input. They run as part of `./scripts/verify.sh`.

## Compatibility and versions

The site root is the latest released contract. Archived releases live under
their exact `/vX.Y.Z/` prefix and contain their own Markdown, discovery files,
downloads, and manifest. Never combine values from different versions.

Breaking or migration-relevant changes are recorded in the repository
changelog. Generated assets carry the same release identifier as the site that
serves them.

## Retrieval boundaries

Use published documentation, Markdown outputs, token downloads, and manifest
entries. Do not treat repository process data, build caches, intake material,
or generated Pages history as brand guidance. Marks remain subject to the
trademark and brand-asset terms even when token values or code are MIT licensed.


---
Source: https://projectious-work.github.io/brand/v4.1.0/docs/ai/index.md
