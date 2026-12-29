---
title: v4.3.0 — Clearer controls, charts, and shadows on dark pages
linkTitle: v4.3.0 — Clearer controls, charts, and shadows on dark pages
description: Measured chart colours, control borders, and shadows for every appearance, and a theme for generated standards pages.
date: 2026-12-29T15:45:00+01:00
changes:
  - kind: Added
    text: Added --chart-1 to --chart-3, a light value for --border-strong, and shadows for navy and deep.
  - kind: Added
    text: Added a theme for the HTML pages that the company standards tool generates.
  - kind: Changed
    text: --border-strong clears 3:1 on the page and on a card in every appearance.
  - kind: Fixed
    text: Plus Jakarta Sans is the complete original file.
---

## Upgrade

No token was renamed or removed.

- For chart series, use `--chart-1`, `--chart-2`, and `--chart-3` instead of steps of
  the scales. `--midnight-9` is hardly visible in navy and deep.
- For the border of inputs and neutral buttons, use `--border-strong`. If you copied
  its old values, replace them with the values below.
- If you ship Plus Jakarta Sans, take the new file and its licence text together.

## Added

| Token | Light | Navy and deep |
|---|---|---|
| `--chart-1` | `#1d3352` | `#c5daf0` |
| `--chart-2` | `#e05232` | `#e05232` |
| `--chart-3` | `#546a82` | `#627a92` |

- `--shadow-1` to `--shadow-3` have values for navy and deep.
- The theme for [generated standards pages](/docs/themes/standards/).

## Changed

| Token | Appearance | v4.2.0 | v4.3.0 |
|---|---|---|---|
| `--border-strong` | Light | none | `#7490b2` |
| `--border-strong` | Navy | `#4d7098` | `#627a92` |
| `--border-strong` | Deep | `#3a5c7e` | `#627a92` |

- Repositories of projectious.work may copy the standards theme with the logo. See
  [Licensing](/docs/governance/licensing/).

## Fixed

- Plus Jakarta Sans is the complete file of its publisher instead of a Latin subset.
- The elevation example shows its shadows in light again.

See the repository
[change log](https://github.com/projectious-work/brand/blob/main/CHANGELOG.md)
for the complete notes.
