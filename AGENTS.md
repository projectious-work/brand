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

## Application profiles

`standards.toml` declares the profiles, which
`.standards/application-profiles.md` defines. They apply to these parts:

| Component | Profile |
|---|---|
| Brand guide and documentation (`src/content/`) | Primary: documentation or website |
| Tokens, styles, logos, and templates (`src/static/downloads/`) | Secondary: library or SDK |
| Brand manifest and token formats | Secondary: schema, protocol, or process package |
| Brand MCP server (`mcp/`) | Secondary: MCP server |
| Release and deployment (`scripts/`) | Overlay: host-gated release |

- Platforms: the site runs in current evergreen browsers; the MCP server runs on
  Linux and macOS with Python 3.11 or newer.
- Distribution: GitHub Pages, and this repository by Git tag.
- Release gate: `./scripts/verify.sh`. There is no CI, and GitHub workflow files
  are prohibited.
- Not applicable: runtime configuration and application logging. The site is
  static, and the MCP server reads one bundled file and has no settings.
- *Twelve-Factor App*: only factors I, II, and V apply. The MCP server is a local
  stdio process without backing services. No deviation beyond the company list.

## Commands

```sh
./scripts/serve-docs.sh                              # local site
./scripts/build-docs.sh                              # production build into public/
./scripts/verify.sh                                  # all checks; run before every PR
uv run --script scripts/build_tokens.py              # regenerate the token downloads
uv run --script scripts/build_standards_theme.py     # regenerate the standards theme
uv run --script scripts/build_social_preview.py      # redraw the social preview image
uv run --script scripts/build_terminology.py         # regenerate the terminology tables
uv run --script scripts/build_brand_manifest.py      # regenerate the manifest
UPDATE_FIXTURES=1 uv run pytest -k golden            # accept a changed MCP interface
uv run --script scripts/build_mcp_reference.py       # regenerate the MCP tool reference
uv run python tests/evaluate_mcp.py                  # agent evaluation; needs a signed-in claude
./scripts/security-scan.sh                           # secrets, advisories, licences
```

Hugo extended, Go, Node.js, and `uv` are required. The contrast audit needs
Chromium: run `uv run --with playwright playwright install chromium`, or set
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` to an installed one.

## Working rules

- After a change in `brand.yaml`, regenerate the tokens, the standards
  theme, the terminology, and the manifest in the same commit.
  The SCSS in `src/assets/scss` styles the site and has to match;
  `scripts/check-tokens.sh` compares the two.
- Renaming or removing a token, or changing its value, is a breaking change. A
  small colour correction that only restores the documented contrast is not, but
  needs a minor release.
  `CHANGELOG.md` defines the term for this design system.
- After a change to an MCP tool, run the last three MCP commands above in that
  order. A renamed tool or parameter is a breaking change.
- Check every visual change in light, navy, and deep.
- Follow the [Terminology page](src/content/docs/terminology.md) in everything you
  write.
- Branches, pull requests, and releases follow
  `.standards/git-branching-and-releases.md`.
- A new feature that needs a contract first gets a specification in
  `docs/specs/<slug>/v1/`. See `.standards/specification-layout-and-lifecycle.md`. A fix does not.
- Record an architecture decision as an ADR in `docs/adrs/`.
- Never push to `main`, never edit `gh-pages` by hand, and never use
  `--no-verify`. [CONTRIBUTING.md](CONTRIBUTING.md) has the local steps.
- Hard-wrap Markdown at 80 columns, except tables, URLs, front matter, and code.
- Never edit `.devcontainer/Dockerfile`; use `Dockerfile.local`.
- This repository uses no external skills, plugins, hooks, or MCP servers. Before you
  add one, pin it, have it reviewed, and list it here (`ABL-046` to `ABL-048`).

## History: processkit archive

This repository used processkit until December 2026. Its records are in
`archive/processkit/`. They are read-only; do not edit or extend them. The last
complete processkit setup is commit `9afb4e64b5d03f14699ffc76ac48be818cbd8e91`,
tag `processkit-final`. See
[ADR 0001](docs/adrs/0001-remove-processkit.md).

## Company standards

<!-- BEGIN COMPANY_STANDARDS: generated by standards.py; do not edit -->

Company standards v5.3.0 from <https://github.com/projectious-work/standards>, vendored in `.standards/` (license: `.standards/README.md`). `s-*` skills load on demand; the full standard they name is authoritative. *Italic* terms are [Semantic Anchors](https://github.com/llm-coding/Semantic-Anchors/tree/b297e1b84b6d8f72db99700f8cde033fdb387d03): canonical meaning applies; standards state only deviations. Never edit `.standards/`, the skills, or this block; run `python3 .standards/standards.py check`.

### Always on: communication

*BLUF*: answer or next action first; commands, paths, snippets before prose.
Number steps (fewest, one action each); restate state across turns or use
the task tool. Finished work: what works, how to check it, what remains; end
with one 2-minute next action only if work is open. Errors: cause, location,
fix. Flag unverified claims; never fake certainty. Estimate human work in
minutes or hours, with the assumption. No preamble, recap, pleasantries, or
tangents; offer a second topic at the end. Rank long lists in
*MECE Principle* groups of 5; never truncate reviews, audits, or findings.
Confirm destructive or outward-facing actions first; "explain" gets full
depth.
Sub-agent briefs and reports: result, evidence, unknowns.
Details: `.standards/agent-communication.md`.

### Always on: execution budget

At most 3 sub-agents at once, in waves; keep core work yourself. Cheapest
reliable model (`models.toml`, if present), default effort; follow-ups to the
agent holding the context, new tasks in a new session. Filter long output. Review
gates: 2 rounds (`agents.review_rounds`); failed verifications: 1 rerun. After 2
failed repairs, park the change with a ticket; one summary to the owner. Unattended
runs need enforced cost and call limits. Push batches. Never poll.
Details: `.standards/agent-execution-budget.md`.

### Always on: working agreement

Read `standards.toml` first. Never: secrets in code or config (`SDC-001`),
hand fixes in running containers (`VER-028`), hardcoded stand-ins for live
values (`VER-027`), placeholders or test data in production (`VER-026`).
Merge per `approval.mode`; deletions and releases go to a person (`GIT-074`);
repair failing checks, never merge them (`GIT-075`). Fix code, not prompts (`ABL-025`).
Unasked (`WRK-003`): no scope, dependency, interface, weakened check, delete, release, or outward change.
Details: `.standards/working-agreement.md`.

<!-- END COMPANY_STANDARDS -->
