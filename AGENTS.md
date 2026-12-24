# AGENTS.md

Instructions for every agent and person working on this repository. Provider files
such as `CLAUDE.md` only point here.

## What this is

The brand and design system of projectious.work: documentation, logos, design
tokens, document templates, and a read-only MCP server. The Hugo site in `src/` is
published at <https://projectious-work.github.io/brand/>.

This repository is the authority for every brand value and brand term. Other
products read its released contract.

- `src/content/docs/` is the normative documentation.
- `src/data/brand.yaml` is the structured source for tokens and terminology.
- `src/static/downloads/` and the tables on the Terminology page are generated
  from it. Never edit them by hand.
- `mcp/` serves the generated manifest over stdio.
- `input/` is material from the designer. It is a reference, not a contract.

The site uses the Hugo theme
[brand-theme-hugo-vanilla](https://github.com/projectious-work/brand-theme-hugo-vanilla),
pinned in `src/go.mod`. Fix a theme problem there, not with an override here.

## Commands

```sh
./scripts/serve-docs.sh                              # local site
./scripts/build-docs.sh                              # production build into public/
./scripts/verify.sh                                  # all checks; run before every PR
uv run --script scripts/build_tokens.py              # regenerate the token downloads
uv run --script scripts/build_terminology.py         # regenerate the terminology tables
uv run --script scripts/build_brand_manifest.py      # regenerate the manifest
```

Hugo extended, Go, Node.js, and `uv` are required. The contrast audit needs
Chromium: run `uv run --with playwright playwright install chromium`, or set
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` to an installed one.

## Working rules

- After a change in `brand.yaml`, regenerate all three outputs in the same commit.
  The SCSS in `src/assets/scss` styles the site and has to match;
  `scripts/check-tokens.sh` compares the two.
- Renaming or removing a token, or changing its value, is a breaking change.
  `CHANGELOG.md` defines the term for this design system.
- Check every visual change in light, navy, and deep.
- Follow the [Terminology page](src/content/docs/terminology.md) in everything you
  write.
- Record an architecture decision as an ADR in `docs/adrs/`.
- Never push to `main`, never edit `gh-pages` by hand, and never use
  `--no-verify`. [CONTRIBUTING.md](CONTRIBUTING.md) has the local steps.
- Hard-wrap Markdown at 80 columns, except tables, URLs, front matter, and code.
- Never edit `.devcontainer/Dockerfile`; use `Dockerfile.local`.

## History: processkit archive

This repository used processkit until December 2026. Its records are in
`archive/processkit/`. They are read-only; do not edit or extend them. The last
complete processkit setup is commit `9afb4e64b5d03f14699ffc76ac48be818cbd8e91`,
tag `processkit-final`. See
[ADR 0001](docs/adrs/0001-remove-processkit.md).
