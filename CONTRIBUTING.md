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
   be on GitHub or an explicit statement in the active agent conversation.

A feature that needs a contract starts with a specification in `spec/<slug>/v1/`,
as `.standards/specification-layout-and-lifecycle.md` describes. A fix does not.

## Releases

1. Create `release/vX.Y.Z` from `main`. It holds one commit,
   `chore(release): vX.Y.Z`, with the version metadata, the changelog, and the
   release page. Squash-merge it after the owner approves.
2. From a clean, synchronized `main`, run `./scripts/release.sh vX.Y.Z`. It
   verifies the site, tags the squash commit, creates the GitHub release, and
   publishes the versioned archive and the latest site.

`gh-pages` holds generated output only. Never develop on it.

## Reporting issues

Use GitHub Issues for bugs, licensing questions, and asset requests. For security concerns, see [`SECURITY.md`](./SECURITY.md) instead of opening a public issue.
