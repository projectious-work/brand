---
title: Asset provenance
linkTitle: Provenance
weight: 40
description: Per-asset source, licence, and attribution status for every third-party dependency.
---

The authoritative inventory is
the project provenance inventory
in the repository. Check it before adding an asset or shipping collateral.

## Fonts

Self-hosted, used without modification, and shipped with their SIL OFL 1.1
licences.

| File | SHA-256 | Source |
|---|---|---|
| `plus-jakarta-sans-latin-variable.woff2` | `153fc85b70298beeb1d61a5f723331649e7f23bb77302a66e61cb3e2fbdb5e79` | `@fontsource-variable/plus-jakarta-sans@5.3.0` |
| `source-sans-3-latin-variable.woff2` | `5f16566f7a40d39b339ad26be151fa5a1ab1f0c2574c7a2e619765584a1acbd8` | `WOFF2/VF/SourceSans3VF-Upright.ttf.woff2` in [adobe-fonts/source-sans 3.052R](https://github.com/adobe-fonts/source-sans/tree/3.052R) |
| `ibm-plex-mono-latin-400.woff2` | `ba204497f16b6d334cee9d1e963a831b73e3a56e1d6300a8489d18df7214b350` | `fonts/complete/woff2/IBMPlexMono-Regular.woff2` in `@ibm/plex-mono@2.5.0` |
| `ibm-plex-mono-latin-500.woff2` | `33faf307fa6031fb4062276d7320a6d632de890cbb347576fd80cfa01077bc25` | `fonts/complete/woff2/IBMPlexMono-Medium.woff2` in `@ibm/plex-mono@2.5.0` |

The [theme for generated standards pages](/docs/themes/standards/) contains unchanged
copies of the first three files and their licences.

**Do not subset Source Sans 3 or IBM Plex Mono.** Adobe reserves the font name
"Source" and IBM the name "Plex". Under the OFL, a subset is a modified version
and may not carry a reserved name without written permission. Both files are
therefore the complete originals; their file names keep `latin` so that existing
links work. Plus Jakarta Sans has no reserved name, and its file is a Latin
subset.

## Icons and photography

Neither is bundled in this repository. Both are cleared for future use:

| Source | Licence | Attribution | Commercial |
|---|---|---|---|
| Tabler Icons | MIT | Not required in UI | Allowed |
| Unsplash | Unsplash License | Not required | Allowed |
| Pexels | Pexels License | Not required | Allowed |

## Original work

All logo files, design tokens, document templates, and design-system documents
are original work, © projectious.work, under the brand-asset terms in
[Licensing](/docs/governance/licensing/).

## Review status

Last reviewed **2026-08-13**: the four declared font binaries and Font Awesome
are the only bundled third-party font assets. Their licence material ships with
the files.

{{% callout title="Adding a bundled asset" type="warning" %}}
If you commit a third-party binary — a font file, an icon SVG, an image — add a
row to the provenance inventory recording its individual source, licence, and
attribution requirement. Do not rely on the summary tables above.
{{% /callout %}}
