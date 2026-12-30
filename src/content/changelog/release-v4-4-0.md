---
title: v4.4.0 — Reliable light appearance and complete token exports
linkTitle: v4.4.0 — Reliable light appearance and complete token exports
description: An explicit light appearance works on a dark system, shadows combine with rims, and the exports hold every token that the guide names.
date: 2026-12-30T21:30:00+01:00
changes:
  - kind: Added
    text: Added the dark code colours, a light --surface-2, --on-solid-*, and --fixed-control-text to the exports.
  - kind: Changed
    text: --color-warning in light is slightly darker, so that white text is easier to read.
  - kind: Fixed
    text: data-theme="light" wins over a dark system preference.
  - kind: Fixed
    text: Shadows no longer disappear in light when they are combined with a rim.
---

## Upgrade

No token was renamed or removed. Replace your copy of the token files. If you worked
around the light rims or the explicit light appearance, you can remove the workaround.
If you copied the light value of `--color-warning`, replace it.

## Added

| Token | Light | Navy and deep |
|---|---|---|
| `--on-solid-success` | `#ffffff` | `#0e1720` |
| `--on-solid-warning` | `#ffffff` | `#0e1720` |
| `--on-solid-danger` | `#ffffff` | `#0e1720` |
| `--on-solid-info` | `#ffffff` | `#0e1720` |

- `--syntax-plain`, `--syntax-keyword`, and the other eight colours for code on the
  dark panel are in the CSS and Tailwind exports. See [Code](/docs/interface/code/).
- `--surface-2` has a light value, `#f0f3f8`, and is in every export.
- `--fixed-control-text` is the white text on `--color-accent-solid`.

## Changed

- `--color-warning` in light is `#d97e0a` instead of `#ef8b0b`. White text on it
  measures 3.03:1 instead of 2.51:1 and so clears the 3:1 for large text.
- White text on a solid success or warning fill in light is for large text. Smaller
  status text belongs on the tint. See [Colour](/docs/foundations/color/).

## Fixed

- `data-theme="light"` wins over a dark system preference. Before, such a page stayed
  navy.
- `--rim-1`, `--rim-2`, and `--rim-3` no longer void a combined `box-shadow` in light.
- The guide names only exported tokens.
- On a phone, code examples no longer make the page Code scroll sideways, and the
  change log uses the full width.

## Security

- The new theme of this site blocks Markdown links with `javascript:`, `vbscript:`, or
  `data:`, and a repeated search term in a link no longer crashes the browser tab.

See the repository
[change log](https://github.com/projectious-work/brand/blob/main/CHANGELOG.md)
for the complete notes.
