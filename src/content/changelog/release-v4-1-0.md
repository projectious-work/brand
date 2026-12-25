---
title: v4.1.0 — Readable secondary text and original fonts
linkTitle: v4.1.0 — Readable secondary text and original fonts
description: Lighter secondary text in navy and deep, and the original font files of Adobe and IBM.
date: 2026-12-25T21:00:00Z
changes:
  - kind: Changed
    text: Secondary and muted text is lighter in navy and deep and clears 4.5:1 on every elevation surface.
  - kind: Fixed
    text: Source Sans 3 and IBM Plex Mono are the complete, unchanged files of Adobe and IBM.
---

## Upgrade

No token was renamed or removed, and all paths are the same.

- If you copied the old value `#97a8b8` for secondary or muted text, replace it
  with `#acbac6`, or use the tokens.
- If a native app loads Source Sans 3 by the family name inside the file, change
  that name to `SourceSans3VF`. Websites need no change.

## Changed

- `--color-text-secondary` and `--color-text-muted` are `#acbac6` in navy and deep
  instead of `#97a8b8`. On a dialog the text measures 4.56:1 instead of 3.71:1.
  Light, the slate scale, and the code and terminal colours are unchanged.
- The repository follows the company standards v5.0.0.

## Fixed

- Source Sans 3 and IBM Plex Mono are the complete files of Adobe and IBM instead
  of Latin subsets, because a subset may not carry their reserved font names.
  Source Sans 3 grows from 29 to 170 KB, each file of IBM Plex Mono from 15 to
  about 50 KB.
- The licence files of both fonts are the original ones.

See the repository
[change log](https://github.com/projectious-work/brand/blob/main/CHANGELOG.md)
for the complete notes.
