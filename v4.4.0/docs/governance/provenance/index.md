# Asset provenance

> Per-asset source, licence, and attribution status for every third-party dependency.


The authoritative inventory is
the project provenance inventory
in the repository. Check it before adding an asset or shipping collateral.

## Fonts

Self-hosted, used without modification, and shipped with their SIL OFL 1.1
licences.

| File | SHA-256 | Source |
|---|---|---|
| `plus-jakarta-sans-latin-variable.woff2` | `49c62cf1fb70f225ea113361f0134a48858c3a7d0175173aa3e38a0c6c8539d2` | `fonts/webfonts/PlusJakartaSans[wght].woff2`, version 2.071, in [tokotype/PlusJakartaSans `18d1cd2`](https://github.com/tokotype/PlusJakartaSans/tree/18d1cd2f7ea10481919d2f05c1f7064b7307fc26) |
| `source-sans-3-latin-variable.woff2` | `5f16566f7a40d39b339ad26be151fa5a1ab1f0c2574c7a2e619765584a1acbd8` | `WOFF2/VF/SourceSans3VF-Upright.ttf.woff2` in [adobe-fonts/source-sans 3.052R](https://github.com/adobe-fonts/source-sans/tree/3.052R) |
| `ibm-plex-mono-latin-400.woff2` | `ba204497f16b6d334cee9d1e963a831b73e3a56e1d6300a8489d18df7214b350` | `fonts/complete/woff2/IBMPlexMono-Regular.woff2` in `@ibm/plex-mono@2.5.0` |
| `ibm-plex-mono-latin-500.woff2` | `33faf307fa6031fb4062276d7320a6d632de890cbb347576fd80cfa01077bc25` | `fonts/complete/woff2/IBMPlexMono-Medium.woff2` in `@ibm/plex-mono@2.5.0` |

The [theme for generated standards pages](/docs/themes/standards/) contains unchanged
copies of the first three files and their licences.

**Do not subset a font.** Adobe reserves the font name "Source" and IBM the name
"Plex". Under the OFL, a subset is a modified version and may not carry a reserved
name without written permission. Plus Jakarta Sans has no reserved name, but the
same rule applies here, so that no file raises the question. All four files are
the complete originals; their file names keep `latin` so that existing links work.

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


---
Source: https://projectious-work.github.io/brand/v4.4.0/docs/governance/provenance/index.md
