# Generated standards pages

> A ready-made theme for the HTML pages that the company standards tool generates.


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
| `series-1` to `series-3` | `--chart-1` to `--chart-3` | The three chart series of the brand |
| Logo | The mark without the wordmark | The wordmark is never a static image |
| Fonts | Complete original files | The brand does not subset fonts, because two of the names are reserved |

The fonts are embedded in every page and add about 375 KB to it.


---
Source: https://projectious-work.github.io/brand/v4.3.0/docs/themes/standards/index.md
