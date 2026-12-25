# v4.2.0 — Readable links and status text on dark dialogs

> New tokens for links and accent text, and lighter status text in navy and deep.


## Upgrade

No token was renamed or removed. To get the readable colours in navy and deep:

- For links, use `--color-text-link` instead of `--midnight-11`.
- For accent text, use `--color-text-accent` instead of `--orange-11` or
  `--color-accent-light`.
- For status text, use the `-fg` tokens. If you copied their old values, replace
  them with the values below.

## Added

- `--color-text-link` is `#93bfe4` in navy and deep, and `--color-text-accent` is
  `#fba37c`. On a dialog they measure 4.66:1 and 4.58:1.

## Changed

| Token in navy and deep | v4.1.0 | v4.2.0 |
|---|---|---|
| `--color-success-fg` | `#6cc090` | `#7ec89d` |
| `--color-warning-fg` | `#eda44a` | `#eeab57` |
| `--color-danger-fg` | `#f08b80` | `#fba0a0` |
| `--color-info-fg` | `#8aacc8` | `#93bfe4` |

The scales, solid colours, tints, and the code and terminal colours are unchanged.

## Fixed

- The documented contrast of status text on its tint in light is the measured one.

See the repository
[change log](https://github.com/projectious-work/brand/blob/main/CHANGELOG.md)
for the complete notes.


---
Source: https://projectious-work.github.io/brand/v4.2.0/changelog/release-v4-2-0/index.md
