# Contributing

This repository holds proprietary brand assets alongside MIT-licensed code/automation (see [`LICENSE.md`](./LICENSE.md)). Contributions are handled differently depending on which category they touch.

## Brand authority (`src/`)

Changes to logos, colour scales, typography specifications, or
licence/trademark terms are proprietary to projectious.work. The normative
human documentation is under `src/content/docs/`; structured values live in
`src/data/brand.yaml`. Open an issue before submitting a change—do not submit
unsolicited redesigns.

## Code, tokens, and templates

Generated token downloads (`src/static/downloads/tokens/`) and scripts are
MIT-licensed and open to PRs. Before submitting:

1. Open an issue describing the bug or change.
2. Keep PRs scoped to one concern.
3. If an asset depends on a third-party source, update the public provenance
   documentation with its source, licence, version, and hashes.

## Git identity

Commits to this repository should use the canonical project identity:

```
Projectious <info@projectious.work>
```

Set it per-repo before committing:

```
git config user.name "Projectious"
git config user.email "info@projectious.work"
```

Contributions from individuals should still be attributable via the PR/commit metadata on the hosting platform (e.g., GitHub co-author trailers); the canonical identity is for commits made on behalf of the project itself.

## Branches and pull requests

The repository follows *GitHub Flow* with *Conventional Commits*, as defined in
[`.standards/git-branching-and-releases.md`](.standards/git-branching-and-releases.md).
`main` is the only long-lived line of development.

1. Synchronize `main` and create a short-lived branch named
   `<prefix>/[<issue>-]<slug>`, at most 40 characters after the prefix:
   - `feat/` for a feature;
   - `fix/` for a bug fix;
   - `chore/` for refactoring, documentation, tests, build, and dependencies;
   - `spec/` for a specification.
2. Make focused changes and run `./scripts/verify.sh`. There is no CI, so put the
   result in the pull request.
3. Open a pull request linked to its issue. Its title becomes the squash commit,
   so it is a Conventional Commit of at most 72 characters whose type matches the
   branch prefix.
4. After the owner approves, squash-merge and delete the branch. The approval can
   be on GitHub or an explicit statement in the active agent conversation. An agent
   may merge a change of the class `small-fix` (`GIT-079`) without it.

A feature that needs a contract starts with a specification in
`docs/specs/<slug>/v1/`,
as `.standards/specification-layout-and-lifecycle.md` describes. A fix does not.

## Verification

`./scripts/verify.sh` runs every check below and is the gate for each pull request.
It prints how many items each check selected, and a check that selected none fails.
A release runs it again on the release commit. `uv.lock` pins the Python tools.

| Check | Tool |
|---|---|
| Token, App, standards theme, terminology, manifest, and tool reference parity | `scripts/build_*.py --check`, `scripts/check-tokens.sh` |
| Site build, AI discovery files, internal links | Hugo, `scripts/check-discovery.mjs`, `scripts/check-links.mjs` |
| Social preview template draws and fits | `scripts/build_social_preview.py --check` with Chromium |
| Contrast in light, navy, and deep | `scripts/audit_contrast.py` with Chromium |
| Python format, lint, and types | Ruff, mypy |
| MCP server | pytest over stdio in both protocol revisions |
| Secrets, advisories, licences | `scripts/security-scan.sh` |
| Vendored standards and settings | `.standards/standards.py check` |

Before a release, and after a change to a tool name, description, or schema, also
run `uv run python tests/evaluate_mcp.py`. It needs a signed-in Claude Code and
gives a model five real tasks. Put the result in the pull request.

### Security test plan

An open finding of severity medium or above blocks a release.

| Class | Method | Tool | Gate |
|---|---|---|---|
| Injection into commands, paths, queries | Static analysis; negative tests of resource URIs | Ruff rules `S`, pytest | every pull request |
| Parsers and decoders of untrusted input | Property test of the draft check | Hypothesis | every pull request |
| Output encoding, cross-site scripting | Hugo escapes templates; no page takes user input; Content Security Policy without inline scripts | review of template changes | every pull request |
| Headers | Policy in a `meta` element, because GitHub Pages sets no headers | `scripts/check-discovery.mjs` | every pull request |
| Secrets | Scan of all tracked files | detect-secrets 1.5.0 | every pull request |
| Dependencies and licences | Advisory and licence scan | pip-audit 2.9.0, `scripts/check_licences.py` | every pull request |
| Agent tool abuse | Unknown tools, arguments, versions, and resources are refused; size limits hold | pytest | every pull request |

These classes do not apply:

- Request forgery, authorization, tokens, request limits, and error exposure of a
  service: nothing here is deployed as a service, and the MCP server is a local
  process without network access.
- Cross-site request forgery and open redirects: the site is static and has no
  session.
- Cryptography: none is used, apart from integrity hashes.
- Containers: `.devcontainer/` is a development environment and is not published.
- Gates that install or elevate: the scripts do neither.

## Dependencies

A new version waits seven days before it is used. `exclude-newer` in
`pyproject.toml` and in the header of `mcp/brand_server.py` enforces this: set both to
a date at least seven days ago, then run `uv lock` and
`uv lock --script mcp/brand_server.py`. A security fix does not wait; the pull request
names the advisory. Look up a new package in its registry before you install it, and
record the result in the pull request.

## Releases

1. Test the security of the external surface, the MCP server, as the skill
   `s-security-test` describes. A person or an agent that did not write the change
   does this. A major release, and at least one release every 12 months, covers all
   tools and resources; any other release covers what changed. Put the tested commit,
   the scope, and the findings by severity in the release pull request, or state that
   the surface did not change.
2. Create `release/vX.Y.Z` from `main`. It holds one commit,
   `chore(release): vX.Y.Z`, with the version metadata, the changelog, the
   release page, and the release description in `docs/releases/vX.Y.Z.md`. The first
   line of that file is the title, `# <title>`. The pull request contains the title and the full description of the
   GitHub release with the sections of `DOC-061`; a link to the changelog is not
   enough. Squash-merge it after the owner approves.
3. In any clone with the script, run `./scripts/publish-release.sh vX.Y.Z`. It runs
   the agent evaluation, tags the squash commit, and creates the GitHub release with
   the approved description. It works in a temporary folder and leaves your files
   alone.
4. Deploy the site from the tag:
   `DOCS_VERSIONS='vX.Y.Z main' ./scripts/deploy-docs.sh`.

On a machine with Hugo, Node.js, and Chromium, one command can replace steps 3 and 4.
Run the agent evaluation yourself first. Then, from a clean, synchronized `main`, run
`./scripts/release.sh vX.Y.Z docs/releases/vX.Y.Z.md`. It verifies the site, tags,
publishes the release, and deploys.

`gh-pages` holds generated output only. Never develop on it.

## Reporting issues

Use GitHub Issues for bugs, licensing questions, and asset requests. For security concerns, see [`SECURITY.md`](./SECURITY.md) instead of opening a public issue.
