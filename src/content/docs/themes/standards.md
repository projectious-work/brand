---
title: Generated standards pages
linkTitle: Standards pages
weight: 30
description: A ready-made theme for the HTML pages that the company standards tool generates.
---

The tool of [projectious-work/standards](https://github.com/projectious-work/standards)
generates HTML pages: approval pages of specifications, the git graph, and the
model charts. Without a theme they look neutral. This theme gives them the
projectious.work look in light and in navy.

Approval pages use a theme since standards v5.0.0, the other two since v5.1.0.

## Use it in a repository

1. Copy the whole folder
   [`src/static/downloads/standards-theme/`](https://github.com/projectious-work/brand/tree/main/src/static/downloads/standards-theme)
   from a brand release, for example to `docs/theme/`. Keep `licenses/`: the font
   licence requires its text next to the font files.
2. Name the theme file in `standards.toml`:

   ```toml
   [theme]
   file = "docs/theme/theme.toml"
   ```

3. Run `python3 .standards/standards.py check`. It refuses a theme with a missing
   file or too little contrast.

Do not edit the copy. For a new look, replace the folder with a newer release.

## Who may copy it

Repositories of projectious.work may copy the folder unchanged, also when they are
public. For everyone else the logo stays reserved. See
[Licensing](/docs/governance/licensing/).

## What the values come from

`scripts/build_standards_theme.py` generates the folder from the brand tokens, and
the verification of this repository fails when the two differ. The comments in
[`theme.toml`](/downloads/standards-theme/theme.toml) name the token of each value.
These choices are specific to the theme:

| Role | Choice | Reason |
|---|---|---|
| Dark | Navy | The format has one dark appearance, and navy is the default |
| `accent-soft` | Neutral tag colours | The pages fill rows and boxes with it, and orange is not for large fills |
| `series-1` to `series-3` in dark | `midnight-12`, `orange-9`, `slate-10` | `midnight-9` and `slate-9` stay below 3:1 on navy surfaces |
| Logo | The mark without the wordmark | The wordmark is never a static image |
| Fonts | Complete original files | Source Sans 3 and IBM Plex Mono may not be subset under their names |

The fonts are embedded in every page and add about 330 KB to it.
