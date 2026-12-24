---
title: v4.0.0 — App design system and terminology
linkTitle: v4.0.0 — App design system and terminology
description: A second design system for mobile apps, a terminology, and an MCP server with four tools.
date: 2026-12-24T21:45:00Z
changes:
  - kind: Added
    text: Added the App design system for mobile apps, and a terminology with preferred and banned terms.
  - kind: Changed
    text: The MCP server has four tools with new names. Clients that call the old names have to change.
  - kind: Fixed
    text: Corrected the contrast of accent tags and of the strong focus ring.
---

## Upgrade

Only one change is breaking. If a prompt or a program calls the tools of the
[brand MCP server](/docs/ai/#brand-mcp-server) by name, change the names:

| v3.0.2 | v4.0.0 |
|---|---|
| `lookup_token` | `brand_lookup_token` |
| `explain_token_role` | `brand_lookup_token`, field `role` |
| `validate_token_reference` | `brand_lookup_token`, field `found` |
| `discover_assets` | `brand_list_resources` |
| `lookup_provenance` | the resource `provenance` |

The server needs Python 3.11 or newer. The command that starts it is the same. No
token was renamed or removed.

## Added

- The [App design system](/docs/app/), a second system for mobile apps, with its
  own tokens, components, and example screens in light and dark.
- The [terminology](/docs/terminology/): preferred terms, banned terms with
  reasons, and a glossary. The MCP server checks a draft against it.
- Tokens for tag pairs, the strong focus ring, and the navy steps of the midnight
  scale.

## Changed

- The site uses theme v0.4.1. Its header fits on a phone.
- The repository follows the company standards v4.2.0.

## Fixed

- Accent tags are readable in light: 8.56:1 instead of 4.10:1.
- The documented contrast of the strong focus ring is the measured one.
- The Do and Don't boxes have their styles back.

## Security

- Every page has a Content Security Policy. Scripts, fonts, and data come only
  from the site itself.

See the repository
[change log](https://github.com/projectious-work/brand/blob/main/CHANGELOG.md)
for the complete notes.
