# Brand MCP server

A read-only server that gives agents the released brand contract over stdio. Start it
from the repository root:

```sh
uv run --script mcp/brand_server.py
```

It needs `uv` and Python 3.11 or newer. The user guide, with the client
configuration and every tool, is
[AI consumption](https://projectious-work.github.io/brand/docs/ai/) on the brand
site.

| File | Content |
|---|---|
| `brand_contract.py` | All rules: lookups, limits, the allowlist. It does not import MCP. |
| `brand_server.py` | The adapter: tool names, descriptions, schemas, errors. |
| `brand_server.py.lock` | Every package with its hash. Update it with `uv lock --script mcp/brand_server.py`. |

## Dependencies

| Package | Purpose |
|---|---|
| `mcp` | The official MCP SDK: protocol, schemas, stdio transport |

## Security

**Assets.** The checkout and the machine of the person who runs the server. All data
that it serves is public. It has no secrets, no settings, and no user accounts.

**Trust boundary.** The client on stdin. Tool arguments and resource URIs can come
from a model that read hostile text, so they are untrusted. The checkout is
trusted: whoever can change it can change the server.

**External processes and network.** None at run time. `uv` downloads the pinned
packages on the first start.

**Storage.** The server writes nothing and does not log drafts.

| STRIDE | Threat | Protection | State |
|---|---|---|---|
| Spoofing | Another process speaks as the client | stdio belongs to the process that started the server | out of scope |
| Tampering | A call changes the checkout | No tool writes; files are read from the manifest allowlist | met: `test_every_listed_resource_can_be_read` |
| Repudiation | A call is not recorded | Read-only public data needs no audit record | out of scope |
| Information disclosure | A URI reads a file outside the contract | Only listed IDs resolve; paths, URLs, and other versions are refused | met: `test_anything_outside_the_allowlist_is_refused` |
| Denial of service | A huge draft or result blocks the client | 100,000 characters in, 100 findings out | met: `test_too_long_text_is_refused` |
| Elevation of privilege | Returned text steers the agent | Content is reviewed brand documentation; a draft is echoed only as the found words | partly met: the client decides how to treat results |

Report a vulnerability as [SECURITY.md](../SECURITY.md) describes.
